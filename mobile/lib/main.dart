import 'package:flutter/material.dart';

import 'core/theme.dart';
import 'features/disputes/disputes_screen.dart';
import 'features/expenses/expenses_screen.dart';
import 'features/finances/finances_screen.dart';
import 'features/plan/plan_screen.dart';
import 'features/profile/profile_screen.dart';
import 'features/trips/trips_screen.dart';

void main() {
  runApp(const TTravelSplitApp());
}

class TTravelSplitApp extends StatelessWidget {
  const TTravelSplitApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'T-Travel Split',
      theme: TBankTheme.light,
      home: const HomeShell(),
    );
  }
}

class HomeShell extends StatefulWidget {
  const HomeShell({super.key});

  @override
  State<HomeShell> createState() => _HomeShellState();
}

class _HomeShellState extends State<HomeShell> {
  int _selectedIndex = 0;

  static const List<Widget> _screens = [
    TripsScreen(),
    ExpensesScreen(),
    FinancesScreen(),
    PlanScreen(),
    DisputesScreen(),
    ProfileScreen(),
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('T-Travel Split')),
      body: _screens[_selectedIndex],
      bottomNavigationBar: NavigationBar(
        selectedIndex: _selectedIndex,
        onDestinationSelected: (index) => setState(() => _selectedIndex = index),
        destinations: const [
          NavigationDestination(icon: Icon(Icons.luggage), label: 'Поездки'),
          NavigationDestination(icon: Icon(Icons.receipt_long), label: 'Расходы'),
          NavigationDestination(icon: Icon(Icons.account_balance_wallet), label: 'Долги'),
          NavigationDestination(icon: Icon(Icons.map), label: 'План'),
          NavigationDestination(icon: Icon(Icons.gavel), label: 'Споры'),
          NavigationDestination(icon: Icon(Icons.person), label: 'Профиль'),
        ],
      ),
    );
  }
}
