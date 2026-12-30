data "azurerm_client_config" "me" {}

resource "azurerm_storage_account" "sa" {
  name                     = "sttaxiops${local.sfx}"
  resource_group_name      = azurerm_resource_group.rg.name
  location                 = azurerm_resource_group.rg.location
  account_tier             = "Standard"
  account_replication_type = "LRS"
}

resource "azurerm_storage_container" "c" {
  for_each             = toset(["dev", "prod-logs", "labelled", "reference"])
  name                 = each.key
  storage_account_name = azurerm_storage_account.sa.name
}

resource "azurerm_role_assignment" "me_blob" {
  scope                = azurerm_storage_account.sa.id
  role_definition_name = "Storage Blob Data Contributor"
  principal_id         = data.azurerm_client_config.me.object_id

}

resource "azurerm_container_registry" "acr" {
  name                = "acrtaxiops${local.sfx}"
  resource_group_name = azurerm_resource_group.rg.name
  location            = azurerm_resource_group.rg.location
  sku                 = "Basic"
}

resource "azurerm_key_vault" "kv" {
  name                = "kv-taxiops-${local.sfx}"
  resource_group_name = azurerm_resource_group.rg.name
  location            = azurerm_resource_group.rg.location
  tenant_id           = data.azurerm_client_config.me.tenant_id
  sku_name            = "standard"

}

resource "azurerm_log_analytics_workspace" "law" {
  name                = "law-taxiops"
  resource_group_name = azurerm_resource_group.rg.name
  location            = azurerm_resource_group.rg.location
  sku                 = "PerGB2018"
}

resource "azurerm_application_insights" "ai" {
  name                = "ai-taxiops"
  resource_group_name = azurerm_resource_group.rg.name
  location            = azurerm_resource_group.rg.location
  workspace_id        = azurerm_log_analytics_workspace.law.id
  application_type    = "web"
}


resource "azurerm_machine_learning_workspace" "mlw" {

  name                    = "mlw-taxiops"
  resource_group_name     = azurerm_resource_group.rg.name
  location                = azurerm_resource_group.rg.location
  application_insights_id = azurerm_application_insights.ai.id
  key_vault_id            = azurerm_key_vault.kv.id
  storage_account_id      = azurerm_storage_account.sa.id

  identity {
    type = "SystemAssigned"
  }
}