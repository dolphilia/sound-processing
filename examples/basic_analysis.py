"""
Basic Audio Analysis Example

This script demonstrates basic audio loading and analysis using librosa.
"""

import numpy as np
import librosa
import librosa.display
import matplotlib.pyplot as plt
import soundfile as sf


def load_audio(file_path, sr=22050):
    """
    Load an audio file.

    Args:
        file_path: Path to the audio file
        sr: Sample rate (default: 22050 Hz)

    Returns:
        y: Audio time series
        sr: Sample rate
    """
    y, sr = librosa.load(file_path, sr=sr)
    print(f"Loaded audio: {file_path}")
    print(f"Duration: {librosa.get_duration(y=y, sr=sr):.2f} seconds")
    print(f"Sample rate: {sr} Hz")
    return y, sr


def analyze_audio(y, sr):
    """
    Perform basic audio analysis.

    Args:
        y: Audio time series
        sr: Sample rate
    """
    # Calculate basic features
    tempo, beats = librosa.beat.beat_track(y=y, sr=sr)
    chroma = librosa.feature.chroma_stft(y=y, sr=sr)
    spectral_centroids = librosa.feature.spectral_centroid(y=y, sr=sr)[0]

    print(f"\nAnalysis Results:")
    print(f"Estimated tempo: {tempo:.2f} BPM")
    print(f"Number of beats: {len(beats)}")
    print(f"Spectral centroid (mean): {np.mean(spectral_centroids):.2f} Hz")


def visualize_waveform(y, sr):
    """
    Visualize audio waveform and spectrogram.

    Args:
        y: Audio time series
        sr: Sample rate
    """
    fig, ax = plt.subplots(2, 1, figsize=(12, 8))

    # Waveform
    librosa.display.waveshow(y, sr=sr, ax=ax[0])
    ax[0].set_title('Waveform')
    ax[0].set_xlabel('Time (s)')
    ax[0].set_ylabel('Amplitude')

    # Spectrogram
    D = librosa.amplitude_to_db(np.abs(librosa.stft(y)), ref=np.max)
    img = librosa.display.specshow(D, sr=sr, x_axis='time', y_axis='hz', ax=ax[1])
    ax[1].set_title('Spectrogram')
    fig.colorbar(img, ax=ax[1], format='%+2.0f dB')

    plt.tight_layout()
    plt.savefig('audio_analysis.png')
    print("\nVisualization saved to: audio_analysis.png")
    plt.close()


def generate_sine_wave(frequency=440, duration=2.0, sr=22050):
    """
    Generate a simple sine wave for testing.

    Args:
        frequency: Frequency in Hz (default: 440 Hz = A4)
        duration: Duration in seconds
        sr: Sample rate

    Returns:
        y: Audio time series
    """
    t = np.linspace(0, duration, int(sr * duration))
    y = 0.5 * np.sin(2 * np.pi * frequency * t)
    return y


def main():
    """
    Main function - demonstrates basic usage.
    """
    print("Sound Processing Example\n")
    print("=" * 50)

    # Generate a test sine wave
    print("\nGenerating test sine wave (440 Hz)...")
    y = generate_sine_wave(frequency=440, duration=2.0)
    sr = 22050

    # Save the generated audio
    output_path = 'test_sine.wav'
    sf.write(output_path, y, sr)
    print(f"Saved test audio to: {output_path}")

    # Analyze the audio
    print("\n" + "=" * 50)
    analyze_audio(y, sr)

    # Visualize
    print("\n" + "=" * 50)
    print("\nGenerating visualization...")
    visualize_waveform(y, sr)

    print("\n" + "=" * 50)
    print("\nExample completed successfully!")
    print("\nTo analyze your own audio file, use:")
    print("  y, sr = load_audio('path/to/your/audio.wav')")
    print("  analyze_audio(y, sr)")
    print("  visualize_waveform(y, sr)")


if __name__ == "__main__":
    main()
