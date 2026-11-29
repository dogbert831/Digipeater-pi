#!/bin/bash

FILE=/home/kk7rpi/.telem-seq

SEQ=$(cat "$FILE" 2>/dev/null)
SEQ=${SEQ:-0}

SEQ=$(((SEQ + 1) % 1000))

echo "$SEQ" > "$FILE"
echo "$SEQ"
