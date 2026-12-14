public class Koala {
    String nom;
    int age;

    Koala(String nom, int age) {
        this.nom = nom;
        this.age = age;
    }

    String presentation() {
        return "Je suis le koala " + nom + " et j'ai " + age + " ans !";
    }

    void anniversaire() {
        age++;
    }
}
