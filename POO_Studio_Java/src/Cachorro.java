public class Cachorro {
    String nome, raca;

    public void latir() {
        System.out.println(nome + " (" + raca + ") diz: Au au!");
    }

    public static void main(String[] args) {
        if (args.length < 2) return;
        Cachorro dog = new Cachorro();
        dog.nome = args[0];
        dog.raca = args[1];
        dog.latir();
    }
}