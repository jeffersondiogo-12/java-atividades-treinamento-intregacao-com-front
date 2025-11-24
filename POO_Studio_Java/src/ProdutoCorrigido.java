public class ProdutoCorrigido {
    String nome;
    double preco;

    public ProdutoCorrigido(String nome, double preco) {
        this.nome = nome;
        this.preco = preco;
    }

    public String getNome() { return nome; }

    public static void main(String[] args) {
        ProdutoCorrigido p = new ProdutoCorrigido("Notebook Debug", 3000);
        System.out.println("Sucesso! Objeto criado: " + p.getNome() + " - " + p.preco);
    }
}