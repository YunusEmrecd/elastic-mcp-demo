import os
from dotenv import load_dotenv

load_dotenv()
ELASTIC_HOST = os.getenv("ELASTIC_HOST")
ELASTIC_USERNAME = os.getenv("ELASTIC_USERNAME")    
ELASTIC_PASSWORD = os.getenv("ELASTIC_PASSWORD")
