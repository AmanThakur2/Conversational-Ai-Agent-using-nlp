echo "Starting model download..."

pip install --quiet gdown

gdown --fuzzy "https://drive.google.com/file/d/1VO0SdKgn_R5ribbeYlm7V1gk2lU1QNpq/view?usp=drive_link" -O ../models/models.zip

# Unzip everything into ../models
unzip -o ../models/models.zip -d ../models

# Remove the zip file
rm ../models/models.zip

echo "All models downloaded and ready in ../models/"
