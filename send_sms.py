import os
from dotenv import load_dotenv
import boto3

# Carica il file .env (LOCAL)
load_dotenv(dotenv_path="/.env")

# REMOTO / DEFAULT
# load_dotenv()

# Leggi le variabili d’ambiente
AWS_ACCESS_KEY = os.getenv("AWS_ACCESS_KEY_ID")
AWS_SECRET_KEY = os.getenv("AWS_SECRET_KEY")

# Configurazione AWS
sns = boto3.client(
    "sns",
    region_name="eu-central-1",
    aws_access_key_id=AWS_ACCESS_KEY,
    aws_secret_access_key=AWS_SECRET_KEY
)

# Parametri SMS
params = {
    "Message": "Questo è un messaggio di prova inviato tramite AWS SNS",
    "PhoneNumber": "+39333333",
    "MessageAttributes": {
        "AWS.SNS.SMS.SenderID": {
            "DataType": "String",
            "StringValue": "Nurebo"
        },
        "AWS.SNS.SMS.SMSType": {
            "DataType": "String",
            "StringValue": "Transactional"
        }
    }
}

# Invio SMS
try:
    response = sns.publish(**params)
    print("SMS inviato!", response)
except Exception as e:
    print("Errore:", e)
