import json
import requests

def get_pdf_parse(pdf_path):
    headers = {
        'Authorization': f"Bearer os.getenv('ADE_API_KEY')"
    }

    url = 'https://api.va.landing.ai/v1/ade/parse'

    # Set the model (optional)
    data = {
        'model': 'dpt-2-latest'
    }

    # Upload a document 
    document = open(pdf_path, 'rb')
    files = {'document': document}

    response = requests.post(url, files=files, data=data, headers=headers)
    return response.json()
