public class App {
    public static void main(String[] args) throws Exception {
        Rectangle r1 = new Rectangle(),
                r2 = new Rectangle();
        // Dimensions du premier rectangle
        r1.largeur = 5;
        r1.longueur = 3;
        // Dimensions du second rectangle
        r2.largeur = 8;
        r2.longueur = 2.5;
        System.out.println("Surfaces");
        System.out.println(r1.surface());
        System.out.println(r2.surface());
        // Troisième rectangle
        Rectangle r3 = new Rectangle();
        r3.largeur = 10;
        r3.longueur = 30;
        System.out.println(r3.surface());
        System.out.println("Périmètre");
        System.out.println(r1.perimetre());
        System.out.println(r2.perimetre());
        System.out.println(r3.perimetre());
        System.out.println("Présentation");
        System.out.println(r1.presentation());
        System.out.println(r2.presentation());
        System.out.println(r3.presentation());
    }
}
