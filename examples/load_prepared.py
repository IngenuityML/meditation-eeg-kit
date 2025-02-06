"""We demonstrate loading instructor-prepared EEG tables."""

import argparse

from meditation_eeg_kit import load_dataset

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("prepared_path")
    args = parser.parse_args()
    dataset = load_dataset(args.prepared_path)
    print(dataset.data.shape)
    print(dataset.target.value_counts())
    print(dataset.feature_dictionary.head())
