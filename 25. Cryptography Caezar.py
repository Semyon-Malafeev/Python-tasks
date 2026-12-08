def validate_way_crypto():
    print('Введите путь направление шифрования л или п')

    while True:
        st = input().strip().lower()

        if st not in ['л', 'п']:
            print('Ошибка. Введите л или п.')
            continue

        return st


def validate_language():
    print('Введите язык р или а')

    while True:
        st = input().strip().lower()

        if st not in ['р', 'а']:
            print('Ошибка. Введите р или а.')
            continue

        return st


def validate_step_shift(lang):
    print('Введите сдвиг шифрования')

    while True:
        num_str = input().strip()

        if num_str == '' or not num_str.isdigit():

            if lang == 'р':
                print('Ошибка. Введите целое число от 1 до 32')
                continue

            else:
                print('Ошибка. Введите целое число от 1 до 25')
                continue

        num = int(num_str)

        if lang == 'р':

            if num <= 0 or num >= 33:
                print('Ошибка. Введите целое число от 1 до 32')
                continue

        else:
            if num <= 0 or num >= 26:
                print('Ошибка. Введите целое число от 1 до 25')
                continue

        return num


def main_crypto(st, way_crypto, language, step_shift):
    en_low = 'abcdefghijklmnopqrstuvwxyz'
    en_up = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    ru_low = "абвгдежзийклмнопрстуфхцчшщъыьэюя"
    ru_up = "АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"

    crpt_st = ''

    for i in st:
        if way_crypto == 'п':
            if language == 'р' and i.islower() and i in ru_low:
                crpt_st += ru_low[(ru_low.find(i) + step_shift) % 32]
            elif language == 'р' and i.isupper() and i in ru_up:
                crpt_st += ru_up[(ru_up.find(i) + step_shift) % 32]
            elif language == 'а' and i.islower() and i in en_low:
                crpt_st += en_low[(en_low.find(i) + step_shift) % 26]
            elif language == 'а' and i.isupper() and i in en_up:
                crpt_st += en_up[(en_up.find(i) + step_shift) % 26]
            else:
                crpt_st += i
        if way_crypto == 'л':
            if language == 'р' and i.islower() and i in ru_low:
                crpt_st += ru_low[(ru_low.find(i) - step_shift) % 32]
            elif language == 'р' and i.isupper() and i in ru_up:
                crpt_st += ru_up[(ru_up.find(i) - step_shift) % 32]
            elif language == 'а' and i.islower() and i in en_low:
                crpt_st += en_low[(en_low.find(i) - step_shift) % 26]
            elif language == 'а' and i.isupper() and i in en_up:
                crpt_st += en_up[(en_up.find(i) - step_shift) % 26]
            else:
                crpt_st += i

    return crpt_st


print('Введите строку для шифрования или дешифрования:')
st = input()

way_crypto = validate_way_crypto()
language = validate_language()
step_shift = validate_step_shift(language)

print('Шифрованный текст:')
print(main_crypto(st, way_crypto, language, step_shift))
