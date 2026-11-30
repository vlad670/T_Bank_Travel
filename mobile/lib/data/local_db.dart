/// Локальная база данных (заготовка под Drift / SQLite).
class LocalDatabase {
  final List<Map<String, dynamic>> trips = [];
  final List<Map<String, dynamic>> expenses = [];
  final List<Map<String, dynamic>> planItems = [];

  void clear() {
    trips.clear();
    expenses.clear();
    planItems.clear();
  }
}
