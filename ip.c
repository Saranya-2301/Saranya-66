#include <iostream>
using namespace std;

class Rectangle {
    int width, height;
public:
    Rectangle(int w, int h) : width(w), height(h) {}
    int area() { return width * height; }
    ~Rectangle() { cout << "Rectangle destroyed\n"; }
};

int main() {
    Rectangle r(5, 3);
    cout << "Area: " << r.area() << endl;
    return 0;
}