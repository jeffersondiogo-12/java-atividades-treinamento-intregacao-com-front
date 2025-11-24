public class Produto {
    private String nome;
    private double preco;
    private int quantidade;

    public Produto(String nome, double preco, int quantidade) {
        this.nome = nome;
        this.preco = (preco >= 0) ? preco : 0;
        this.quantidade = (quantidade >= 0) ? quantidade : 0;
    }

    public double getValorTotal() {
        return preco * quantidade;
    }

    public static void main(String[] args) {
        if (args.length < 3) return;
        try {
            String n = args[0];
            double p = Double.parseDouble(args[1]);
            int q = Integer.parseInt(args[2]);

            Produto prod = new Produto(n, p, q);
            System.out.printf("Produto: %s\nPreço Unit: R$ %.2f\nEstoque: %d\nTotal: R$ %.2f\n", 
                prod.nome, prod.preco, prod.quantidade, prod.getValorTotal());
        } catch (NumberFormatException e) {
            System.out.println("Erro: Verifique os números digitados.");
        }
    }
}