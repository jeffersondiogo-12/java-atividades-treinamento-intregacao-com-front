public class Animal {
    String nome, tipo;
    int idade = 0;

    public void aniversario() { idade++; }

    public static void main(String[] args) {
        if (args.length < 3) return;
        Animal a = new Animal();
        a.nome = args[0];
        a.tipo = args[1];
        int anosPassados = Integer.parseInt(args[2]);

        for(int i=0; i<anosPassados; i++) a.aniversario();
        
        System.out.println(a.nome + " (o " + a.tipo + ") agora tem " + a.idade + " anos.");
    }
}