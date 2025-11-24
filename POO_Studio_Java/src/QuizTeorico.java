public class QuizTeorico {
    public static void main(String[] args) {
        if (args.length < 1) return;
        int q = Integer.parseInt(args[0]);
        System.out.println("--- Gabarito Questão " + q + " ---");
        
        switch(q) {
            case 26:
                System.out.println("a) F | b) V | c) V | d) F | e) V | f) V");
                break;
            case 27:
                System.out.println("a) V (Encapsulamento protege dados)");
                System.out.println("b) F (Get/Set são públicos)");
                System.out.println("c) V (Validamos no setter)");
                break;
            case 28:
                System.out.println("a) F | b) V | c) V | d) V | e) V | f) V");
                break;
            default:
                System.out.println("Questão desconhecida. Tente 26, 27 ou 28.");
        }
    }
}