python -m venv .venv

source .venv/bin/activate

pip install -r requirements.txt

to clean env 
rm -rf .venv

python -m venv .venv
source .venv/bin/activate 

export SYSTEM_MODE=demo
python -m agent.main

export SYSTEM_MODE=prod
export TEAMS_JWT="YOUR_PROD_JWT_TOKEN"
python -m agent.main
