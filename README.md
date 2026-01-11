# OGG to MP3 Converter

OGGファイルをMP3形式に変換するシンプルなデスクトップアプリケーションです。

## 概要

このアプリケーションは、OGG形式の音声ファイルを高品質なMP3ファイルに変換するためのGUIツールです。ffmpegを使用して変換処理を行い、メタデータの保持にも対応しています。

## 機能

- OGGファイルをMP3形式に変換
- 直感的なグラフィカルユーザーインターフェース
- 変換進行状況のリアルタイム表示
- メタデータ（タグ情報）の保持
- 高品質な音声変換（品質設定：2/10、0が最高品質）
- 変換ログの表示
- macOS、Windows、Linux対応

## スクリーンショット

> アプリケーションのスクリーンショットをここに追加してください

## 前提条件

- Python 3.8以上
- ffmpeg（音声変換エンジン）

## インストール

### 1. ffmpegのインストール

#### macOS
```bash
brew install ffmpeg
```

#### Windows
1. [FFmpeg公式サイト](https://ffmpeg.org/download.html)からダウンロード
2. ダウンロードしたファイルを解凍し、binフォルダをPATHに追加

#### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install ffmpeg
```

#### Linux (Fedora/RHEL)
```bash
sudo dnf install ffmpeg
```

### 2. アプリケーションのインストール

リポジトリをクローン:
```bash
git clone https://github.com/your-username/ogg-to-mp3-converter.git
cd ogg-to-mp3-converter
```

依存関係をインストール（開発用）:
```bash
pip install -r requirements.txt
```

## 使い方

### コマンドラインから起動

```bash
python main.py
```

### 使用手順

1. アプリケーションを起動
2. 「参照」ボタンをクリックして、変換したいOGGファイルを選択
3. 出力ディレクトリを指定（デフォルトはデスクトップ）
4. 「変換開始」ボタンをクリック
5. 変換が完了するまで待機
6. 完了メッセージが表示されたら、指定したディレクトリにMP3ファイルが生成されています

## 開発者向け情報

### 開発環境のセットアップ

1. リポジトリをクローン
```bash
git clone https://github.com/your-username/ogg-to-mp3-converter.git
cd ogg-to-mp3-converter
```

2. 仮想環境を作成（推奨）
```bash
python -m venv venv
source venv/bin/activate  # macOS/Linux
# または
venv\Scripts\activate     # Windows
```

3. 依存関係をインストール
```bash
pip install -r requirements.txt
```

### プロジェクト構造

```
ogg-to-mp3-converter/
├── main.py              # メインアプリケーションコード
├── setup.py             # py2appビルド設定
├── requirements.txt     # Python依存関係
├── LICENSE              # MITライセンス
├── README.md            # このファイル
└── .gitignore          # Git除外設定
```

### macOSアプリケーションのビルド

py2appを使用してスタンドアロンの.appバンドルを作成:

```bash
# 開発モード（エイリアスモード）
python setup.py py2app -A

# リリースモード（スタンドアロン）
python setup.py py2app
```

ビルドされたアプリケーションは `dist/` ディレクトリに生成されます。

### 技術スタック

- **言語**: Python 3.13
- **GUI**: tkinter（Python標準ライブラリ）
- **音声変換**: ffmpeg
- **macOSアプリビルド**: py2app

### コードの特徴

- **マルチスレッド**: UI のフリーズを防ぐため、変換処理を別スレッドで実行
- **エラーハンドリング**: ffmpegのインストール確認、ファイル存在確認などの堅牢なエラー処理
- **ユーザビリティ**: リアルタイムログ表示、進行状況バーによる視覚的フィードバック

## トラブルシューティング

### ffmpegが見つからないエラー

アプリケーション起動時に「ffmpegが見つかりません」という警告が表示される場合:

1. ffmpegがインストールされているか確認
```bash
ffmpeg -version
```

2. インストールされていない場合は、上記のインストール手順に従ってffmpegをインストール

3. PATHが正しく設定されているか確認

### 変換が失敗する場合

- 入力ファイルが正しいOGG形式か確認
- 出力ディレクトリへの書き込み権限があるか確認
- ログウィンドウでエラーメッセージを確認

## ライセンス

このプロジェクトはMITライセンスの下で公開されています。詳細は [LICENSE](LICENSE) ファイルを参照してください。

## 貢献

プルリクエストを歓迎します。大きな変更の場合は、まずissueを開いて変更内容を議論してください。

## 作者

OGG to MP3 Converter

## 謝辞

- [FFmpeg](https://ffmpeg.org/) - 強力なマルチメディアフレームワーク
- [py2app](https://py2app.readthedocs.io/) - Python macOSアプリケーションビルダー
