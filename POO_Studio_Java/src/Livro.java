public class Livro {
    String titulo, autor;

    public Livro(String titulo, String autor) {
        this.titulo = titulo;
        this.autor = autor;
    }

    public static void main(String[] args) {
        if (args.length < 2) return;
        Livro l = new Livro(args[0], args[1]);
        System.out.println("Livro cadastrado: '" + l.titulo + "' por " + l.autor);
    }
}