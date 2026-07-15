class Contact:
    def __init__(self , name , phoneno , email , address):
        self.name = name
        self.phoneno = phoneno
        self.email = email
        self.address = address
    

class ContactBook:
    def __init__(self):
        self.contacts = []
    
    def add_contact(self, contact : Contact = Contact("", 0, "", "")):
        for c in self.contacts:
            if contact.phoneno == c.phoneno or contact.email == c.email:
                print("contact already exists")
                return
        self.contacts.append(contact)
    
    def search_by_name(self , name : str) -> Contact:
        if len(name.strip()) == 0:
            return None
        for contact in self.contacts:

            if name == contact.name:
                return contact
        return None
    def search_by_phoneno(self , phoneno : int) -> Contact:
        for contact in self.contacts:
            if phoneno == contact.phoneno:
                return contact
        return None
    
    def change_name(self , old_name : str, new_name : str):
        contact = self.search_by_name(old_name)

        if contact is None:
            print("contact does not exist")
            return
        contact.name = new_name
    def change_email(self ,phoneno:int, email : str):
        contact = self.search_by_phoneno(phoneno)

        if contact is None:
            print("contact does not exist")
            return
        contact.email = email
    def change_address(self, phoneno:int, address : str):
        contact = self.search_by_phoneno(phoneno)

        if contact is None:
            print("contact does not exist")
            return
        contact.address = address 
    def change_phone(self , old_phoneno : int, new_phoneno):
        contact = self.search_by_phoneno(old_phoneno)

        if contact is None:
            print("contact does not exist")
            return
        contact.phoneno = new_phoneno
    def delete_contact(self , phoneno : int):
        
        contact = self.search_by_phoneno(phoneno)

        if contact is None:
            print("please enter a valid phoneno")
            return
        self.contacts.remove(contact)
    def show_contacts(self):
        if self.contacts == []:
            print("no contacts")
            return
        for contact in self.contacts:
            print("-" * 20)
            print(f"name: {contact.name}")
            print(f"phone no: {contact.phoneno}")
            print(f"email: {contact.email}")
            print(f"address: {contact.address}")
            print("-" * 20)
        
        
def show_contact(contact : Contact):
    if contact is None:
        print("contact not found")
        return
    print("-" * 20)
    print(f"name: {contact.name}")
    print(f"phone no: {contact.phoneno}")
    print(f"email: {contact.email}")
    print(f"address: {contact.address}")
    print("-" * 20)
if __name__ == "__main__":

    contact_book = ContactBook()
    running = True
    while running:

        print("1. add contact")
        print("2. show contact")
        print("3. search contact")
        print("4. delete contact")
        print("5. update contact")
        print("6. exit")

        op = int(input("Choose option: "))

        match op:
            case 1:
                name = input("name: ")
                phoneno = int(input("phone no: "))
                email = input("email: ")
                address = input("address: ")
                contact_book.add_contact(Contact(name,phoneno,email,address))
            case 2:
                contact_book.show_contacts()
            case 3:
                print("1. search by phone no")
                print("2. search ny name")

                op1 = int(input("Choose option: "))

                if op1 == 1:
                    phoneno = int(input("phone no: "))
                    contact = contact_book.search_by_phoneno(phoneno)
                    show_contact(contact)
                elif op1 == 2:
                    name = input("name: ")
                    conatact = contact_book.search_by_name(name)
                    show_contact(contact)
                
            case 4:
                phoneno = int(input("phoneno: "))
                contact_book.delete_contact(phoneno)
            case 5:
                print("1. change name")
                print("2. change phone no")
                print("3. change address")
                print("4. change email")
                op2 = int(input("Choose option: "))

                if op2 == 1:
                    old_name = input("old name: ")
                    new_name = input("new name: ")
                    contact_book.change_name(old_name,new_name)
                elif op2 == 2:
                    old_phoneno = int(input("old phone no: "))
                    new_phoneno = int(input("new phone no: "))
                    contact_book.change_phone(old_phoneno, new_phoneno)
                elif op2 == 3:
                    phoneno = int(input("phone no: "))
                    address = input("address: ")
                    contact_book.change_address(phoneno,address)
                elif op2 == 4:
                    phoneno = int(input("phone no: "))
                    email = input("email: ")
                    contact_book.change_address(phoneno,email)
                else :
                    print("invalid option")
            case 6:
                running = False