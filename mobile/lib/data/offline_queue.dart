class QueuedMutation {
  QueuedMutation({
    required this.idempotencyKey,
    required this.method,
    required this.path,
    required this.payload,
  });

  final String idempotencyKey;
  final String method;
  final String path;
  final Map<String, dynamic> payload;
}

/// Очередь офлайн-операций, отправляемых при восстановлении сети.
class OfflineQueue {
  final List<QueuedMutation> _pending = [];

  List<QueuedMutation> get pending => List.unmodifiable(_pending);

  void enqueue(QueuedMutation mutation) {
    _pending.add(mutation);
  }

  QueuedMutation? dequeue() {
    if (_pending.isEmpty) return null;
    return _pending.removeAt(0);
  }
}
