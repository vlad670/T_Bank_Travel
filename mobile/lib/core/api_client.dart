import 'dart:convert';
import 'dart:io';

class ApiClient {
  ApiClient({required this.baseUrl});

  final String baseUrl;
  final HttpClient _httpClient = HttpClient();

  Future<Map<String, dynamic>> postJson(
    String path,
    Map<String, dynamic> body, {
    String? idempotencyKey,
  }) async {
    final uri = Uri.parse('$baseUrl$path');
    final request = await _httpClient.postUrl(uri);
    request.headers.contentType = ContentType.json;
    if (idempotencyKey != null) {
      request.headers.set('Idempotency-Key', idempotencyKey);
    }
    request.write(jsonEncode(body));
    final response = await request.close();
    final responseBody = await response.transform(utf8.decoder).join();
    if (response.statusCode < 200 || response.statusCode >= 300) {
      throw HttpException('Request failed (${response.statusCode}): $responseBody', uri: uri);
    }
    return jsonDecode(responseBody) as Map<String, dynamic>;
  }
}
