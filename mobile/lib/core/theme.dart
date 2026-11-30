import 'package:flutter/material.dart';

class TBankTheme {
  static const Color primaryYellow = Color(0xFFFFDD2D);
  static const Color inkDark = Color(0xFF333333);
  static const Color surfaceLight = Color(0xFFF6F7F8);

  static ThemeData get light => ThemeData(
        useMaterial3: true,
        colorScheme: ColorScheme.fromSeed(
          seedColor: primaryYellow,
          primary: primaryYellow,
          onPrimary: inkDark,
          surface: surfaceLight,
        ),
        appBarTheme: const AppBarTheme(
          backgroundColor: primaryYellow,
          foregroundColor: inkDark,
          elevation: 0,
        ),
      );
}
