# Sound Processing Experiments

実験的なサウンドプログラミングのためのリポジトリです。Pythonとライブラリ群を使用して、音声処理、音響分析、サウンド生成などの実験を行います。

## 環境

- Python 3.11+
- pip による依存関係管理

## 使用ライブラリ

- **numpy** - 数値計算
- **scipy** - 科学計算・信号処理
- **librosa** - 音楽・音声分析
- **soundfile** - 音声ファイルI/O
- **matplotlib** - データ可視化
- **pydub** - 音声編集

## セットアップ

### 1. リポジトリのクローン

```bash
git clone <repository-url>
cd sound-processing
```

### 2. 仮想環境の作成

```bash
python3 -m venv venv
```

### 3. 仮想環境の有効化

macOS/Linux:
```bash
source venv/bin/activate
```

Windows:
```bash
venv\Scripts\activate
```

### 4. 依存ライブラリのインストール

```bash
pip install -r requirements.txt
```

## プロジェクト構成

```
sound-processing/
├── .gitignore          # Git除外設定
├── README.md           # このファイル
├── requirements.txt    # 依存ライブラリ
├── src/               # ソースコード
│   └── __init__.py
├── examples/          # サンプルスクリプト
│   └── basic_analysis.py
└── data/              # 音声ファイル置き場
    └── .gitkeep
```

## 使い方

### サンプルスクリプトの実行

基本的な音声分析のサンプルを実行：

```bash
python examples/basic_analysis.py
```

このスクリプトは以下を行います：
- 440Hz（A4音）の正弦波を生成
- 生成した音声を `test_sine.wav` として保存
- 音声の基本的な分析（テンポ、ビート、スペクトル重心など）
- 波形とスペクトログラムを可視化して `audio_analysis.png` として保存

### 自分の音声ファイルを分析

```python
import librosa
from examples.basic_analysis import load_audio, analyze_audio, visualize_waveform

# 音声ファイルを読み込み
y, sr = load_audio('data/your_audio.wav')

# 分析
analyze_audio(y, sr)

# 可視化
visualize_waveform(y, sr)
```

## 実験例

このリポジトリで試せる実験の例：

1. **音声分析**
   - スペクトル解析
   - ピッチ検出
   - テンポ・ビート検出
   - MFCCやクロマ特徴量の抽出

2. **音声生成**
   - シンセサイザー（正弦波、矩形波、ノイズなど）
   - エンベロープ生成（ADSR）
   - FM合成、AM合成

3. **エフェクト処理**
   - フィルタ（ローパス、ハイパス、バンドパス）
   - リバーブ、ディレイ
   - ピッチシフト、タイムストレッチ

4. **可視化**
   - 波形表示
   - スペクトログラム
   - メルスペクトログラム
   - クロマグラム

## データディレクトリ

`data/` ディレクトリに音声ファイルを配置してください。音声ファイルは `.gitignore` で除外されているため、リポジトリにはコミットされません。

## トラブルシューティング

### ライブラリのインストールエラー

一部のライブラリは C拡張を含むため、コンパイラが必要な場合があります：

macOS:
```bash
xcode-select --install
```

### PyAudioのインストール（オプション）

リアルタイム音声処理を行う場合、追加で PyAudio が必要になることがあります：

macOS:
```bash
brew install portaudio
pip install pyaudio
```

Linux:
```bash
sudo apt-get install portaudio19-dev
pip install pyaudio
```

## ライセンス

このプロジェクトは実験用です。

## 参考リソース

- [librosa documentation](https://librosa.org/)
- [scipy.signal documentation](https://docs.scipy.org/doc/scipy/reference/signal.html)
- [Digital Signal Processing (DSP) tutorials](https://www.dspguide.com/)
