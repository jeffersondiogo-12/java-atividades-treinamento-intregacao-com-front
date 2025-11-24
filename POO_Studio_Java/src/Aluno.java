public class Aluno {
    String nome;
    double n1, n2;

    public Aluno(String nome, double n1, double n2) {
        this.nome = nome;
        this.n1 = n1;
        this.n2 = n2;
    }

    public double getMedia() { return (n1 + n2) / 2.0; }

    public String getSituacao() {
        double m = getMedia();
        if (m >= 7) return "Aprovado";
        if (m >= 5) return "Recuperação";
        return "Reprovado";
    }

    public static void main(String[] args) {
        if (args.length < 3) return;
        Aluno a = new Aluno(args[0], Double.parseDouble(args[1]), Double.parseDouble(args[2]));
        System.out.printf("Aluno: %s | Média: %.1f | Status: %s\n", a.nome, a.getMedia(), a.getSituacao());
    }
}