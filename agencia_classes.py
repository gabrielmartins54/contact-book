'''
Desenvolva uma agenda de contatos utilizando Programação Orientada a Objetos. O programa deve seguir as especificidades:

Ter uma classe Contact contendo os atributos: name, phone e email
Ter uma classe ContactBook contendo quatro métodos:
Um método para adicionar contato.
Um método para listar contatos.
Um método para buscar contatos.
Um método para remover contatos.
Criar um arquivo principal para a aplicação que deve instanciar as duas classes criadas anteriormente e desenvolver e chamar cada um dos métodos desenvolvidos de acordo com a opção escolhida.

'''
import string

class Contact:
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError("O nome deve ser uma string")
        self._name = value.capitalize()

    @property
    def phone(self):
        return self._phone

    @phone.setter
    def phone(self, value):
        if not isinstance(value, int):
            raise TypeError("O número deve ser um inteiro")
        self._phone = value

    @property
    def email(self):
        return self._email
    
    @email.setter
    def email(self, value):
        if not isinstance(value, str):
            raise TypeError("O email deve ser uma string")
        self._email = value


class ContactBook():
    def __init__(self):
        self.contatos = []

    def add_contact(self, contact):
        if not isinstance(contact, Contact):
            raise TypeError("Isso não é um contato válido!")
        self.contatos.append(contact)     
        print("Contato adicionado!")   
        
    def show_contacts(self):
        if not any(self.contatos):
            print("Nenhum contato adicionado")
        else:      
            for contact in self.contatos:
                print(f'Nome: {contact.name}\nTelefone: {contact.phone}\nEmail: {contact.email}')

    def search_contacts(self, search):
        matches = []
        search = search.lower().strip()

        for contact in self.contatos:
            if (search in contact.name.lower() or search in str(contact.phone) or search in contact.email.lower()):               
                matches.append(contact)

        if not matches:
            print("Nenhum resultado encontrado")
            return
        
        print("Contatos encontrados: \n")
        for c in matches:
            print(f'Nome: {c.name}\nTelefone: {c.phone}\nEmail: {c.email}\n\n')        
        

    def delete_contacts(self, value):
        for contact in self.contatos:
            if value in (contact.name, contact.phone, contact.email):
                print(f"Apagando {contact.name} da sua lista de contatos")
                self.contatos.remove(contact)
                print('Contato removido!')
                break
