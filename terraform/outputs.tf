output "web_server_public_ip" {
  description = "Địa chỉ IP công cộng của Web Server"
  value       = aws_instance.web_server.public_ip
}