import re
def normalize_phone(phone_numbers):
    cleaned_text = re.sub(r'[^\d+]', ' ', phone_numbers)
    phone_list=cleaned_text.split()
    normalised=[]
    for num in phone_list:
        if num.startswith("+380"):
            normalised.append(num)
        
        elif num.startswith("380"):
            normalised.append("+"+num)
        else:
            normalised.append("+380"+num)
    
    return normalised