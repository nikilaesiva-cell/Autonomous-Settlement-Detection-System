import os
from time import sleep
from google import genai
from google.genai import types
import PIL.Image
q_prompt="Imagine you are flying a drone and are seeing everything from an aerial view. Does this image show any place of human recidence(like buildings, huts, etc).  Response should be in JSON format {'y/n': YES/NO, 'reason': if YES add what human recidence you found and how many of each, if NO say NONE} Make the answer as consise as possible."
client=genai.Client(api_key="-----")
model="gemini-2.5-flash"
img_folder_path=r"---------"
img_adress_list=[]
for f in os.listdir(img_folder_path):
 if f.lower().endswith(".png"):
  full_adress=os.path.join(img_folder_path, f)
  img_adress_list.append(full_adress)
i=1
for adress in img_adress_list:
 print("opening img: ", adress)
 img=PIL.Image.open(adress)
 response=client.models.generate_content(
  model=model,
  contents=[q_prompt, img],
  config=types.GenerateContentConfig(response_mime_type="application/json", temperature=0.1)
 )
 i+=1
 print("img {i}: ", adress, "output: ", response.text)
 sleep(13)