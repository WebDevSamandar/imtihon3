def get_phone_number(contacts: dict[str, str], search_name: str) -> str:
    search_name = search_name.lower()
    for name, number in contacts.items():
        if name.lower() == search_name:
            return number
    return "Kantakt topilmadi!"
    
contacts = {
 "Ali": "+998901112233",
 "Vali": "+998909998877",
 "Hasan": "+998938889900"
}
 
search_name = "Vali"
print(get_phone_number(contacts, search_name))