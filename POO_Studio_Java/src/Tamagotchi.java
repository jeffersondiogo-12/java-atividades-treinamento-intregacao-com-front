public class Tamagotchi {
    int fome = 50, felicidade = 50;

    public void interagir(int comida, int brincadeira) {
        fome -= (comida * 10);
        if (fome < 0) fome = 0;
        
        felicidade += (brincadeira * 10);
        if (felicidade > 100) felicidade = 100;
    }

    public String getHumor() {
        if (felicidade > 70) return "Feliz";
        if (felicidade > 30) return "Normal";
        return "Triste";
    }

    public static void main(String[] args) {
        if (args.length < 3) return;
        Tamagotchi t = new Tamagotchi();
        System.out.println("Tamagotchi: " + args[0]);
        
        int c = Integer.parseInt(args[1]);
        int b = Integer.parseInt(args[2]);
        
        t.interagir(c, b);
        System.out.println("Status: Fome " + t.fome + "% | Felicidade " + t.felicidade + "%");
        System.out.println("Humor: " + t.getHumor());
    }
}