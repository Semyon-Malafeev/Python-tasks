en_low = 'abcdefghijklmnopqrstuvwxyz'
en_up = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
st = input()
arr = st.split(' ')
crpt = ''
cnt = 0

for i in arr:
    cnt = 0
    for j in i:
        if j in en_low or j in en_up:
            cnt += 1
    for j in i:
        if j in en_low:
            crpt += en_low[(en_low.find(j) + cnt) % 26]
        elif j in en_up:
            crpt += en_up[(en_up.find(j) + cnt) % 26]
        else:
            crpt += j
    crpt += ' '

print(crpt)
