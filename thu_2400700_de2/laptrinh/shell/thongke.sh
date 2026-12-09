#!/bin/bash
file="$HOME/thu_2400700_de2/Hoso/tailieu/tonghop.csv"

so_dong=$(wc -l < "$file")
so_tu=$(wc -w < "$file")

echo "Tong so dong trong file tonghop.csv la: $so_dong"
echo "Tong so tu trong file tonghop.csv la: $so_tu"
