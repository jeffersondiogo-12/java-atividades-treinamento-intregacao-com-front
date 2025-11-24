public class Hora {
    int h, m, s;
    public static void main(String[] args) {
        if (args.length < 3) return;
        Hora t = new Hora();
        t.h = Integer.parseInt(args[0]);
        t.m = Integer.parseInt(args[1]);
        t.s = Integer.parseInt(args[2]);
        System.out.printf("Horário Formatado: %02d:%02d:%02d\n", t.h, t.m, t.s);
    }
}