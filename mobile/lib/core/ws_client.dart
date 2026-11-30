import 'dart:async';
import 'dart:io';

class TripWebSocketClient {
  WebSocket? _socket;
  final StreamController<String> _eventsController = StreamController<String>.broadcast();

  Stream<String> get events => _eventsController.stream;

  Future<void> connect(String wsUrl) async {
    _socket = await WebSocket.connect(wsUrl);
    _socket!.listen(
      (data) => _eventsController.add(data.toString()),
      onError: _eventsController.addError,
      onDone: () => _socket = null,
    );
  }

  void send(String message) {
    _socket?.add(message);
  }

  Future<void> dispose() async {
    await _socket?.close();
    await _eventsController.close();
  }
}
