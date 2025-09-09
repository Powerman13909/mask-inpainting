import requests
from PIL import Image
from io import BytesIO
from config_8 import HF_READ_APIKEY
def generate_inpainting_image(prompt, image_path, mask_path):
    API_URL = 'https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-inpainting'
    headers = {"Authorization": f'Bearer {HF_READ_APIKEY}'}
    with open(image_path, "rb") as  img_file:
        image_data = img_file.read()
    with open(mask_path, "rb") as mask_file    :
        mask_data = mask_file.read()
    payload = {"input":prompt}    
    files = {"image":("image.png", image_data, "image/png"),
             "mask":("mask.png", mask_data, "image/png")}
    response = requests.post(API_URL, headers=headers, data=payload, files=files)
    if response.status_code == 200:
        inpainted_image = Image.open(BytesIO(response.content))
        return inpainted_image
    else:
        raise Exception(f"Request failed with status code {response.status_code}: {response.text}")
def main()        :
    print("WElcom to inpainting and restoration challenge")
    print('This activtity allows you to restore or transfrom parts of an existing image ')
    print("PRovide an base image , a mask indicating the areas to  modify, a text prompt describing the changes")
    print("TYpe 'exit' at any prompt to quit.\n")
    while True:
        prompt = input("Enter an description for the inpainting(or 'exit' to quit):\n")
        if prompt.lower() == "exit":
            print("Goodbye")
            break
        image_path = input('Enter the path to the base image(ex:base_img.png):\n')
        if image_path.lower() == 'exit':
            break
        mask_path = input("Enter the path to the mask image(ex:mask.png):\n")
        if mask_path.lower() == 'exit':
            
            break
        try:
            print("\nProcessing inapinting")
            result_image =  generate_inpainting_image(prompt, image_path, mask_path)
            result_image.show()
            save_option = input("Do you want to save the ionpainted image(yes/no):").strip().lower()
            if save_option == "yes":
                file_name = input("Enter a name for this file (without extension): ").strip()
                result_image.save(f"{file_name}.png\n")
                print(f"Image saved as {file_name}.png\n")
            print("-" * 80 +'\n' )    
        except Exception as e:
            print(f"An error occurred:{e}")

if __name__ == "__main__"            :
    main()
                
                
        