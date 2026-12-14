public class Rectangle {
    double largeur, longueur;

    public double surface() {
        return largeur * longueur;
    }

    public double perimetre() {
        return 2 * (largeur + longueur);
    }

    public String presentation() {
        return "Rectangle{largeur=" + largeur + ", longueur=" + longueur + "}";
    }
}
