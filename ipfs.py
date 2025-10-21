import requests
import json

# --- Key and URLs ---
PINATA_JWT = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VySW5mb3JtYXRpb24iOnsiaWQiOiJkNjdiYzdjYi05MTE0LTQ5YzgtYWI0Yy04ZGVlZWMxMjE3ODUiLCJlbWFpbCI6Imx1eWFuZ3RAc2Vhcy51cGVubi5lZHUiLCJlbWFpbF92ZXJpZmllZCI6dHJ1ZSwicGluX3BvbGljeSI6eyJyZWdpb25zIjpbeyJkZXNpcmVkUmVwbGljYXRpb25Db3VudCI6MSwiaWQiOiJGUkExIn0seyJkZXNpcmVkUmVwbGljYXRpb25Db3VudCI6MSwiaWQiOiJOWUMxIn1dLCJ2ZXJzaW9uIjoxfSwibWZhX2VuYWJsZWQiOmZhbHNlLCJzdGF0dXMiOiJBQ1RJVkUifSwiYXV0aGVudGljYXRpb25UeXBlIjoic2NvcGVkS2V5Iiwic2NvcGVkS2V5S2V5IjoiOTU1ZmNkOTRiMDU1YzJhNDlmNzMiLCJzY29wZWRLZXlTZWNyZXQiOiJmMzUxNjQ0NTkzZTAxZDdjYWUwY2UxMDMxMjY5ZjAyNDM3ZWU3ZDA3ZTFlNmMxZWJjZTliYzgxMmZmMDE3Yzg1IiwiZXhwIjoxNzkyNTUwMzQyfQ.z4A-AADdQAes2KKQH6u6pKLpAJ-gmFfkZ2taa_rjRCs"
PINATA_PIN_URL = "https://api.pinata.cloud/pinning/pinJSONToIPFS"
PUBLIC_GATEWAY_URL = "https://gateway.pinata.cloud/ipfs/"

def pin_to_ipfs(data):
  assert isinstance(data,dict), f"Error pin_to_ipfs expects a dictionary"
  
  #YOUR CODE HERE
  headers = {
      "Authorization": f"Bearer {PINATA_JWT}"
  }
  
  payload = {
      "pinataMetadata": {
          "name": "Assignment JSON File" 
      },
      "pinataContent": data
  }

  cid = None 
  try:
    response = requests.post(PINATA_PIN_URL, json=payload, headers=headers)
    response.raise_for_status() 
    response_json = response.json()
    cid = response_json['IpfsHash']
  except requests.exceptions.RequestException:
    return None 
  except KeyError:
    return None

  return cid

def get_from_ipfs(cid,content_type="json"):
  assert isinstance(cid,str), f"get_from_ipfs accepts a cid in the form of a string"
  
  #YOUR CODE HERE 
  url = f"{PUBLIC_GATEWAY_URL}{cid}"
  
  data = {} 
  try:
    response = requests.get(url, timeout=10)
    response.raise_for_status() 
    data = response.json() 
  except requests.exceptions.RequestException:
    return {} 
  except json.JSONDecodeError:
    return {} 

  assert isinstance(data,dict), f"get_from_ipfs should return a dict"
  return data