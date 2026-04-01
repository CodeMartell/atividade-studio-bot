# from botcity.core import DesktopBot

# def main():
#     bot = DesktopBot()

#     # -------- Campo número --------
#     if not bot.find(r"C:\\Users\\Turma02\\Documentos\\atividade-studio-bot\\resources\\camp-number.png", matching=0.97, waiting_time=10000):
#         print("number-camp não encontrado")
#     else:
#         bot.click()
#         bot.wait(500)
       

#     # -------- Campo nome --------
#     if not bot.find(r"C:\\Users\\Turma02\\Documentos\\atividade-studio-bot\\resources\\camp-name.png", matching=0.97, waiting_time=10000):
#         print("camp-name não encontrado")
#     else:
#         bot.click()
#         bot.wait(500)
        

#     # -------- Campo categoria --------
#     if not bot.find(r"C:\\Users\\Turma02\\Documentos\\atividade-studio-bot\\resources\\camp-category.png", matching=0.97, waiting_time=10000):
#         print("camp-category não encontrado")
#     else:
#         bot.click()
#         bot.wait(500)


# if __name__ == '__main__':
#     main()

from botcity.core import DesktopBot

def main():
    bot = DesktopBot()

    bot.execute(r"C:\\Program Files\\Fakturama2\\fakturama.exe")

if __name__ == '__main__':
    main()