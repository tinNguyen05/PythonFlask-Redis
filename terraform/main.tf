data "aws_ami" "ubuntu" {
    most_recent     = true
    owners          = ["099720109477"]

    filter {
        name   = "name"
        values = ["*ubuntu-noble-24.04-amd64-server-*"] 
    }

    filter {
        name   = "virtualization-type"
        values = ["hvm"]
    }
}

resource "aws_instance" "web_server" {
    ami             = data.aws_ami.ubuntu.id
    instance_type   = var.instance_type
    key_name        = "DevOps"

    subnet_id       = aws_subnet.prod_subnet.id
    vpc_security_group_ids = [aws_security_group.allow_web.id]
    associate_public_ip_address = true

    user_data = file("userdata.sh")

    tags = {
        Name = "Web-Server_Production"
    }

}