enum Color { RED, GREEN, BLUE }

public class Main {
    public static void main(String[] args) {
        Color c = Color.GREEN;
        switch(c) {
            case RED -> System.out.println("Red");
            case GREEN -> System.out.println("Green");
            case BLUE -> System.out.println("Blue");
        }
    }
}