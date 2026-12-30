resource "azurerm_kubernetes_cluster" "aks" {
  name                      = "aks-taxiops"
  resource_group_name       = azurerm_resource_group.rg.name
  location                  = azurerm_resource_group.rg.location
  dns_prefix                = "taxiops"
  sku_tier                  = "Free"
  oidc_issuer_enabled       = true
  workload_identity_enabled = true



  default_node_pool {
    name       = "system"
    vm_size = "Standard_B2s_v2"
    node_count = 2
  }

  identity {
    type = "SystemAssigned"
  }
}

resource "azurerm_role_assignment" "aks_pull" {
  scope                            = azurerm_container_registry.acr.id
  role_definition_name             = "AcrPull"
  principal_id                     = azurerm_kubernetes_cluster.aks.kubelet_identity[0].object_id
  skip_service_principal_aad_check = true
}
