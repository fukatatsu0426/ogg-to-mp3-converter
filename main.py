#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OGGからMP3へ変換するデスクトップアプリケーション
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import subprocess
import os
import sys
import threading
from pathlib import Path


class OggToMp3Converter:
    def __init__(self, root):
        self.root = root
        self.root.title("OGG to MP3 Converter")
        self.root.geometry("600x450")
        self.root.resizable(False, False)
        
        # 変数の初期化
        self.input_file = tk.StringVar()
        self.output_dir = tk.StringVar(value=str(Path.home() / "Desktop"))
        self.is_converting = False
        
        self.setup_ui()
        self.check_ffmpeg()
    
    def setup_ui(self):
        """UIのセットアップ"""
        # メインフレーム
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # タイトル
        title_label = ttk.Label(
            main_frame,
            text="OGG to MP3 Converter",
            font=("Arial", 18, "bold")
        )
        title_label.pack(pady=(0, 20))
        
        # 入力ファイル選択
        input_frame = ttk.LabelFrame(main_frame, text="入力ファイル (OGG)", padding="10")
        input_frame.pack(fill=tk.X, pady=(0, 10))
        
        input_entry_frame = ttk.Frame(input_frame)
        input_entry_frame.pack(fill=tk.X)
        
        self.input_entry = ttk.Entry(input_entry_frame, textvariable=self.input_file, state="readonly")
        self.input_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        
        input_button = ttk.Button(input_entry_frame, text="参照", command=self.select_input_file)
        input_button.pack(side=tk.RIGHT)
        
        # 出力ディレクトリ選択
        output_frame = ttk.LabelFrame(main_frame, text="出力ディレクトリ", padding="10")
        output_frame.pack(fill=tk.X, pady=(0, 10))
        
        output_entry_frame = ttk.Frame(output_frame)
        output_entry_frame.pack(fill=tk.X)
        
        self.output_entry = ttk.Entry(output_entry_frame, textvariable=self.output_dir)
        self.output_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        
        output_button = ttk.Button(output_entry_frame, text="参照", command=self.select_output_dir)
        output_button.pack(side=tk.RIGHT)
        
        # 変換ボタン
        self.convert_button = ttk.Button(
            main_frame,
            text="変換開始",
            command=self.start_conversion,
            style="Accent.TButton"
        )
        self.convert_button.pack(pady=20)
        
        # 進行状況
        progress_frame = ttk.LabelFrame(main_frame, text="進行状況", padding="10")
        progress_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.status_label = ttk.Label(progress_frame, text="準備完了", foreground="green")
        self.status_label.pack(anchor=tk.W, pady=(0, 5))
        
        self.progress_bar = ttk.Progressbar(
            progress_frame,
            mode='indeterminate',
            length=550
        )
        self.progress_bar.pack(fill=tk.X)
        
        # ログ表示エリア
        log_frame = ttk.LabelFrame(main_frame, text="ログ", padding="10")
        log_frame.pack(fill=tk.BOTH, expand=True)
        
        log_scroll = ttk.Scrollbar(log_frame)
        log_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.log_text = tk.Text(log_frame, height=8, yscrollcommand=log_scroll.set)
        self.log_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        log_scroll.config(command=self.log_text.yview)
        
        # スタイル設定
        style = ttk.Style()
        style.configure("Accent.TButton", font=("Arial", 12, "bold"))
    
    def check_ffmpeg(self):
        """ffmpegがインストールされているか確認"""
        try:
            subprocess.run(
                ["ffmpeg", "-version"],
                capture_output=True,
                check=True,
                timeout=5
            )
            self.log("✓ ffmpegが見つかりました")
        except (subprocess.CalledProcessError, FileNotFoundError, subprocess.TimeoutExpired):
            self.log("⚠ ffmpegが見つかりません。インストールが必要です。", "warning")
            messagebox.showwarning(
                "ffmpegが見つかりません",
                "ffmpegがインストールされていません。\n\n"
                "インストール方法:\n"
                "macOS: brew install ffmpeg\n"
                "Windows: https://ffmpeg.org/download.html からダウンロード\n"
                "Linux: sudo apt install ffmpeg (Ubuntu/Debian)"
            )
    
    def select_input_file(self):
        """入力ファイルを選択"""
        filename = filedialog.askopenfilename(
            title="OGGファイルを選択",
            filetypes=[("OGGファイル", "*.ogg"), ("すべてのファイル", "*.*")]
        )
        if filename:
            self.input_file.set(filename)
            self.log(f"入力ファイル: {os.path.basename(filename)}")
    
    def select_output_dir(self):
        """出力ディレクトリを選択"""
        dirname = filedialog.askdirectory(title="出力ディレクトリを選択")
        if dirname:
            self.output_dir.set(dirname)
            self.log(f"出力ディレクトリ: {dirname}")
    
    def log(self, message, level="info"):
        """ログを表示"""
        self.log_text.insert(tk.END, f"[{level.upper()}] {message}\n")
        self.log_text.see(tk.END)
        self.root.update_idletasks()
    
    def validate_inputs(self):
        """入力値を検証"""
        if not self.input_file.get():
            messagebox.showerror("エラー", "入力ファイルを選択してください")
            return False
        
        if not os.path.exists(self.input_file.get()):
            messagebox.showerror("エラー", "入力ファイルが見つかりません")
            return False
        
        if not os.path.exists(self.output_dir.get()):
            try:
                os.makedirs(self.output_dir.get(), exist_ok=True)
            except Exception as e:
                messagebox.showerror("エラー", f"出力ディレクトリを作成できません: {e}")
                return False
        
        return True
    
    def convert_ogg_to_mp3(self):
        """OGGをMP3に変換"""
        input_path = self.input_file.get()
        output_dir = self.output_dir.get()
        
        # 出力ファイル名を生成（拡張子を.mp3に変更）
        input_name = Path(input_path).stem
        output_path = os.path.join(output_dir, f"{input_name}.mp3")
        
        self.log(f"変換開始: {os.path.basename(input_path)}")
        self.log(f"出力先: {output_path}")
        
        try:
            # ffmpegコマンドを実行
            cmd = [
                "ffmpeg",
                "-hide_banner",
                "-y",  # 上書き確認なし
                "-i", input_path,
                "-vn",  # ビデオストリームを無視
                "-c:a", "libmp3lame",  # MP3エンコーダー
                "-q:a", "2",  # 品質設定（0-9、0が最高品質）
                "-map_metadata", "0",  # メタデータをコピー
                "-id3v2_version", "3",  # ID3v2.3タグを使用
                output_path
            ]
            
            self.log(f"実行コマンド: {' '.join(cmd)}")
            
            process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                bufsize=1,
                universal_newlines=True
            )
            
            # プログレスバーを開始
            self.progress_bar.start(10)
            self.status_label.config(text="変換中...", foreground="blue")
            
            # プロセスの完了を待機
            stdout, stderr = process.communicate()
            
            self.progress_bar.stop()
            
            if process.returncode == 0:
                self.log("✓ 変換が完了しました")
                self.status_label.config(text="変換完了", foreground="green")
                messagebox.showinfo("成功", f"変換が完了しました！\n\n{output_path}")
                
                # ボタンを有効化
                self.convert_button.config(state="normal")
                self.is_converting = False
            else:
                self.log(f"✗ 変換エラー: {stderr}", "error")
                self.status_label.config(text="変換失敗", foreground="red")
                messagebox.showerror("エラー", f"変換に失敗しました:\n{stderr}")
                self.convert_button.config(state="normal")
                self.is_converting = False
        
        except Exception as e:
            self.progress_bar.stop()
            self.log(f"✗ エラー: {str(e)}", "error")
            self.status_label.config(text="エラー", foreground="red")
            messagebox.showerror("エラー", f"予期しないエラーが発生しました:\n{str(e)}")
            self.convert_button.config(state="normal")
            self.is_converting = False
    
    def start_conversion(self):
        """変換を開始"""
        if self.is_converting:
            return
        
        if not self.validate_inputs():
            return
        
        self.is_converting = True
        self.convert_button.config(state="disabled")
        self.log_text.delete(1.0, tk.END)
        
        # 別スレッドで変換を実行（UIがフリーズしないように）
        thread = threading.Thread(target=self.convert_ogg_to_mp3, daemon=True)
        thread.start()


def main():
    """メイン関数"""
    root = tk.Tk()
    app = OggToMp3Converter(root)
    root.mainloop()


if __name__ == "__main__":
    main()


