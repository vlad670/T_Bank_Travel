import 'package:flutter_test/flutter_test.dart';
import 'package:t_travel/main.dart';

void main() {
  testWidgets('TTravelSplitApp renders home shell', (WidgetTester tester) async {
    await tester.pumpWidget(const TTravelSplitApp());
    expect(find.text('T-Travel Split'), findsOneWidget);
    expect(find.text('Поездки'), findsWidgets);
  });
}
