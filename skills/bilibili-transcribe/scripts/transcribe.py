#!/usr/bin/env python3
"""
B站视频转录工具
下载B站视频 → Whisper转录 → 输出原始文本
润色步骤由OpenClaw的内置完成（无需API密钥）
"""

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import List


def sanitize_filename(name: str) -> str:
    """清理文件名，移除非法字符"""
    name = re.sub(r'[<>:"/\\|?*]', '', name)
    name = name.strip()
    if len(name) > 200:
        name = name[:200]
    return name or "untitled"


def run_command(cmd: List[str], check: bool = True) -> subprocess.CompletedProcess:
    """运行命令并实时输出"""
    print(f"[执行] {' '.join(cmd)}")
    return subprocess.run(cmd, check=check)


def download_video(url: str, output_dir: Path) -> List[dict]:
    """下载B站视频/音频"""
    print(f"\n[1/2] 下载视频/音频...")
    
    cmd = [
        "yt-dlp",
        "-f", "bestaudio/best",
        "--extract-audio",
        "--audio-format", "wav",
        "--audio-quality", "0",
        "--write-info-json",
        "-o", str(output_dir / "%(title)s.%(ext)s"),
        "--no-playlist",
        url
    ]
    
    try:
        run_command(cmd)
    except subprocess.CalledProcessError:
        print("[提示] 检测到播放列表，下载全部视频...")
        cmd[-2] = "--yes-playlist"
        run_command(cmd)
    
    # 解析下载的文件
    videos = []
    for info_file in output_dir.glob("*.info.json"):
        with open(info_file, 'r', encoding='utf-8') as f:
            info = json.load(f)
        
        title = info.get('title', 'untitled')
        audio_files = list(output_dir.glob(f"{sanitize_filename(title)}.*"))
        audio_files = [f for f in audio_files if f.suffix in ['.wav', '.mp3', '.m4a', '.opus']]
        
        if audio_files:
            videos.append({
                "title": title,
                "audio_file": str(audio_files[0])
            })
    
    return videos


def transcribe_audio(audio_file: str, model: str = "base") -> str:
    """使用Whisper转录音频"""
    print(f"\n[2/2] Whisper转录（模型: {model}）...")
    
    cmd = [
        "whisper",
        audio_file,
        "--model", model,
        "--language", "zh",
        "--output_format", "txt",
        "--fp16", "False",
        "--output_dir", str(Path(audio_file).parent)
    ]
    
    run_command(cmd)
    
    # 读取转录文本
    txt_file = Path(audio_file).with_suffix('.txt')
    if not txt_file.exists():
        raise FileNotFoundError(f"转录文件不存在: {txt_file}")
    
    with open(txt_file, 'r', encoding='utf-8') as f:
        return f.read()


def process_single_video(url: str, model: str, output_dir: Path):
    """处理单个视频"""
    temp_dir = output_dir / "temp"
    temp_dir.mkdir(exist_ok=True)
    
    try:
        # 下载
        videos = download_video(url, temp_dir)
        
        if not videos:
            print("[错误] 未找到下载的音频文件")
            return
        
        for video in videos:
            print(f"\n处理视频: {video['title']}")
            
            # 转录
            raw_text = transcribe_audio(video['audio_file'], model)
            
            # 保存原始文本（等待润色）
            output_file = output_dir / f"{sanitize_filename(video['title'])}_原始.txt"
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(raw_text)
            
            print(f"\n[完成] 原始文本已保存到: {output_file}")
            print(f"[提示] 转录完成，OpenClaw将自动进行润色...")
    
    finally:
        # 清理临时文件
        import shutil
        if temp_dir.exists():
            shutil.rmtree(temp_dir)


def process_batch(url: str, model: str, base_output_dir: Path):
    """处理播放列表/合集（批量）"""
    print("\n[批量模式] 创建独立文件夹...")
    
    # 先获取播放列表信息
    cmd = [
        "yt-dlp",
        "--flat-playlist",
        "--dump-json",
        url
    ]
    
    result = run_command(cmd, check=False)
    if result.returncode != 0:
        print("[警告] 无法获取播放列表信息，使用默认文件夹名")
        folder_name = "bilibili_batch"
    else:
        try:
            first_video = json.loads(result.stdout.split('\n')[0])
            playlist_title = first_video.get('playlist_title') or first_video.get('title', 'bilibili_batch')
            folder_name = sanitize_filename(playlist_title)
        except:
            folder_name = "bilibili_batch"
    
    # 创建独立文件夹
    output_dir = base_output_dir / folder_name
    output_dir.mkdir(exist_ok=True)
    print(f"[文件夹] {output_dir}")
    
    # 处理（复用单个视频逻辑）
    process_single_video(url, model, output_dir)


def main():
    parser = argparse.ArgumentParser(
        description="B站视频转录工具：下载 → Whisper转录 → OpenClaw润色"
    )
    parser.add_argument("url", help="B站视频URL（支持单个视频、合集、播放列表）")
    parser.add_argument(
        "--model",
        choices=["base", "medium", "large"],
        default="base",
        help="Whisper模型大小（默认: base）"
    )
    parser.add_argument(
        "--output",
        default="~/Downloads",
        help="输出目录（默认: ~/Downloads）"
    )
    parser.add_argument(
        "--batch",
        action="store_true",
        help="强制使用批量模式（为播放列表创建独立文件夹）"
    )
    
    args = parser.parse_args()
    
    # 解析输出目录
    output_dir = Path(args.output).expanduser().resolve()
    output_dir.mkdir(exist_ok=True)
    
    print(f"{'='*60}")
    print(f"B站视频转录工具")
    print(f"{'='*60}")
    print(f"URL: {args.url}")
    print(f"Whisper模型: {args.model}")
    print(f"输出目录: {output_dir}")
    print(f"润色: OpenClaw自动完成（无需API密钥）")
    print(f"{'='*60}")
    
    # 判断是否批量模式
    is_batch = args.batch or ('/list' in args.url or 'bvid=' in args.url or '?p=' in args.url)
    
    try:
        if is_batch:
            process_batch(args.url, args.model, output_dir)
        else:
            process_single_video(args.url, args.model, output_dir)
        
        print(f"\n{'='*60}")
        print("[成功] 转录完成！")
        print(f"{'='*60}")
    except Exception as e:
        print(f"\n[失败] {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
