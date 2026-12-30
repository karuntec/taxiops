terraform {
  required_version = ">=1.6"
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~>4.0"
    }
    random = {
      source = "hashicorp/random"
    }
  }
  backend "azurerm" {}
}

provider "azurerm" {
  features {}
  subscription_id = var.subscription_id

}

resource "random_string" "sfx" {
  length  = 5
  upper   = false
  special = false
}

locals {
  sfx = random_string.sfx.result
}

resource "azurerm_resource_group" "rg" {
  name     = "rg-taxiops"
  location = var.location
 }