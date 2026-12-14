public class App {
    public static void main(String[] args) throws Exception {
        Koala b = new Koala("Bobby", 3),
                a = new Koala("Ada", 6);
        System.out.println(b.presentation());
        System.out.println(a.presentation());
        b.anniversaire();
        System.out.println(b.presentation());
    }
}
