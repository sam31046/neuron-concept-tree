#!/bin/bash

LABEL=0
MODEL="resnet50_DR_5class"
OUTPUT_DIR="./results_resnet50_DR_5class"
DATA_DIR="${DR_DATA_DIR:?Set DR_DATA_DIR to your local dataset directory}" 
TAU=16
KEEP_DATA=True
BATCH_SIZE=128
BATCH_SIZE_IG=4
DEVICE="cuda:0"

cd ..

python run.py --label "$LABEL" --model "$MODEL" --output_dir "$OUTPUT_DIR" --data_dir "$DATA_DIR" --tau $TAU --keep_data "$KEEP_DATA" --batch_size "$BATCH_SIZE" --batch_size_ig "$BATCH_SIZE_IG" --device "$DEVICE"
