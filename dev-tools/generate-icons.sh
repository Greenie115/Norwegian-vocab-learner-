#!/bin/bash

# Generate PWA icons from SVG base
# Requires ImageMagick or librsvg-bin (rsvg-convert)

SIZES=(72 96 128 144 152 192 384 512)
BASE_SVG="assets/icon-base.svg"
OUTPUT_DIR="assets"

echo "Generating PWA icons..."

# Check if rsvg-convert is available (preferred)
if command -v rsvg-convert &> /dev/null; then
    echo "Using rsvg-convert for high-quality conversion"
    for size in "${SIZES[@]}"; do
        output_file="$OUTPUT_DIR/icon-${size}x${size}.png"
        rsvg-convert -w $size -h $size "$BASE_SVG" -o "$output_file"
        echo "Generated: $output_file"
    done
# Check if ImageMagick convert is available
elif command -v convert &> /dev/null; then
    echo "Using ImageMagick convert"
    for size in "${SIZES[@]}"; do
        output_file="$OUTPUT_DIR/icon-${size}x${size}.png"
        convert -background transparent "$BASE_SVG" -resize "${size}x${size}" "$output_file"
        echo "Generated: $output_file"
    done
else
    echo "Warning: Neither rsvg-convert nor ImageMagick convert found."
    echo "Please install librsvg-bin or imagemagick to generate PNG icons."
    echo "For now, creating placeholder files..."
    
    # Create placeholder files so the app doesn't break
    for size in "${SIZES[@]}"; do
        output_file="$OUTPUT_DIR/icon-${size}x${size}.png"
        # Create a simple colored square as placeholder
        echo "Creating placeholder: $output_file"
        touch "$output_file"
    done
fi

# Copy base icon as favicon
if [ -f "$OUTPUT_DIR/icon-192x192.png" ]; then
    cp "$OUTPUT_DIR/icon-192x192.png" "$OUTPUT_DIR/favicon.png"
    echo "Created favicon.png"
fi

echo "Icon generation complete!"