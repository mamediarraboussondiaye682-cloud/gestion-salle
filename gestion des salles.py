class salle:
    def init(self,id,nom ,capacite):
        self.id=id;
        self.nom=nom;
        self.capacite=capacite;
def affiche(self):
    print("lid",self.id);
    print("le nom", self.nom);
    print("la capacite", self.capacite);
class Reservation:
    def init ( self,idReservation,nomenseignant,date,h_debut,h_fin,idsalle):
        self.idReservation=idReservation;
        self.nomenseignant=nomenseignant;
        self.date=date;
        self.h_debut=h_debut;
        self.h_fin=h_fin;
        self.idsalle=idsalle;
def affiche(self):
    print("la reserve",self.idReservation);
    print("le nom de lensignant",self.nomenseignant);
    print("la date", self.date)
    print("lheure de debut",self.h_debut);
    print("lheure de fin",self.h_fin);
def ajouter_salle(liste_salle,salle):
    liste_salle.append(salle);
def verifier_disponibilite(reservations,id_salle,h_debut,h_fin):
   for r in Reservation: 
       if r.idsalle ==id_salle:
           if h_debut<=h_fin or h_debut>=h_fin :
               return False;
       return true;
def reserver_salle(reservations,reservation):
    disponible=Reservation(idReservation,nomenseignant,date,h_debut,h_fin,idsalle, id_salle);
    if disponible:
        print("salle reserver");
    else:
        print("salle indisponible");
def afficher_salle(liste_salle):
    for s in salle:
        s.affiche();
def affiche_Reservation(reservations):
   for r in Reservation:
       r.affihe();

liste_salle=[];
reservation=[];
A= salle(1,salle11,30);
B= salle(2,salle22,20);
ajouter_salle(liste_salle,A);
ajouter_salle(liste_salle,B);
r1=reservation(1,diallo,01_02_2025,6,8);
r2=reservation(2,faye,01_02_2025,6,8);
s= afficher_salle(liste_salle);
k= affiche_Reservation(reservation);




     
           
       


