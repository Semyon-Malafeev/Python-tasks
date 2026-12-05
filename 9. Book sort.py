"""Все книги в домашней библиотеке Душнилы, друга Сэма, должны быть обязательно 
отсортированы по возрастанию: сначала по фамилиям авторов, а в случае совпадения 
фамилий – по названиям. Напишите программу, которая проверяет, верно ли отсортированы книги.

На вход программе подаются число n, а затем – n строк, каждая строка представляет собой 
книгу в следующем формате:

<фамилия автора> <инициалы автора>, «<название книги>»
                  
Программа должна вывести «YES» (без кавычек), если книги отсортированы в соответствии с 
пожеланиями Душнилы, или «NO» (без кавычек) в противном случае."""

n = int(input())
stOld = input()
flag = "YES"

for i in range(n - 1):
    stNew = input()
    
    oldAuthor = stOld[:stOld.find(" ")]
    newAuthor = stNew[:stNew.find(" ")]
    oldTitle = stOld[stOld.find("«"):stOld.find("»")]
    newTitle = stNew[stNew.find("«"):stNew.find("»")]
    
    if oldAuthor > newAuthor:
        flag = "NO"
        break
    elif oldAuthor == newAuthor and oldTitle > newTitle:
        flag = "NO"
        break
    else:
        stOld = stNew
        
print(flag)
