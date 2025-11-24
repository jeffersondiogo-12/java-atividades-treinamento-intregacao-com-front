public class Pessoa {
    private String nome;
    private int idade;

    public void setNome(String nome) { this.nome = nome; }
    public void setIdade(int idade) { 
        if (idade >= 0) this.idade = idade; 
    }

    public static void main(String[] args) {
        if (args.length < 2) return;
        Pessoa p = new Pessoa();
        p.setNome(args[0]);
        p.setIdade(Integer.parseInt(args[1]));
        System.out.println("> Registro: " + p.nome + " | " + p.idade + " anos.");
    }
}