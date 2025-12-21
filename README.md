# aws-boto3

Esempi di utilizzo di Boto3 per interagire con servizi AWS

Questo repository contiene script Python semplici che mostrano come usare **Boto3**, l'SDK ufficiale AWS per Python.

### Contenuti
- `s3_operations.py` — Operazioni su S3 (upload, download, list, delete, ecc.)
- `process_image.py` — Elaborazione di immagini
- `send_sms.py` — Invio SMS con SNS
- `downloaded-image.png`, `immagine.png` — File di esempio

### Prerequisiti
- Python 3.x
- `pip install boto3`
- Credenziali AWS configurate (`~/.aws/credentials` o variabili d'ambiente)

### Esecuzione
```bash
python s3_operations.py
python send_sms.py
python process_image.py
