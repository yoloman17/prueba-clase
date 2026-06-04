class Application():
    def __init__(self, title_text, description_text, volume_num):
        self.title = title_text
        self.description = description_text
        self.volume = volume_num
    def print_info(self):
        print('Aplicación', self.title)
        print('Descripción:', self.description)
        print('Tamaño de aplicación:', self.volume)

class MobileApplication(Application):
    #constructor de la clase heredera con un nuevo campo
    def __init__(self, title_text, desription_text, volume_num, system_type_text):
        super().__init__(title_text, desription_text, volume_num)
        self.system_type = system_type_text
    #nuevo método de la clase heredera
    def setup_application(self):
        print('Instalación de', self.system_type, 'la aplicación está completa')

mobile_app = MobileApplication('Mis notas', 'Notas inteligentes y listas', 50, 'Android')
mobile_app1 = MobileApplication('Need for speed', 'Un juego del género de Carreras', 150, 'ios')
mobile_app.print_info()
mobile_app1.print_info()
mobile_app.setup_application()
mobile_app1.setup_application()
