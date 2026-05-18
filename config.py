import os

from dotenv import load_dotenv

load_dotenv()

GPT_OSS_120_KEY = os.getenv("GPT_OSS_120_KEY")
GPT_OSS_120_MODEL = os.getenv("GPT_OSS_120_MODEL")
BASE_URL = os.getenv("BASE_URL")
ONTOLOGY_DIR = os.getenv("ONTOLOGY_DIR")
NAMESPACE = os.getenv("NAMESPACE")
TG_TOKEN = os.getenv("TG_TOKEN")
