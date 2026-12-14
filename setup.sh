echo "Creating virtual environment..."
if [ ! -d ".venv" ]; then
    python3 -m venv .venv
else
    echo "Virtual environment already exists.  Skipping"
fi

echo "Activating virtual environment..."
source .venv/bin/activate

echo "Installing / updating requirements..."
python -m pip install -r requirements.txt

echo "Done!"