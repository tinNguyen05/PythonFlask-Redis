variable "aws_region" {
    default = "ap-southeast-2"
}

variable "instance_type" {
    default = "t3.micro"
}

variable "my_ip" {
    description = "42.115.249.221/32"
    type = string
}