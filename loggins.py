import logging

logging.basicConfig(level=logging.DEBUG,
                    filename="base_donnees.log",
                    filemode="a",


                     format="%(asctime)s - %(levelname)s - %(message)s"
                     )
def utilustaeur(user):
    logging.info( f"tentavie de connexion de {user}")
    if user != "admin":
        logging.warning("user inconnu , ceci est un avertissement !!")
        return False
    logging.info("connexion reussie !")
    return True
def division(a, b):
    logging.debug(f" la division de {a} par {b} !!")
    if b  == 0:
        logging.error("la division par zero est impossible ")
        return None
    div = a / b
    logging.info("division reussie")
    return div


print(utilustaeur("mohamed"))
print(utilustaeur("admin"))
print(division(12,9))



   




