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
    }
}
