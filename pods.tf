# Thrumwell | Fictional deployment record. Local expressions only.
terraform {
  required_version = ">= 1.3.0"
}

locals {
  placements = jsondecode(file("${path.module}/placements.json"))

  # Returning a trial device must not release its place.
  human_pods = {
    for p in local.placements : "${p.hall}/${p.address}" => {
      occupant             = p.occupant
      role                 = p.duty
      seconds_per_customer = p.seconds_per_customer
      inference            = "forward the selected response"
      llm_training         = "retain both answers as a preference pair"
      on_withdrawal        = "close the device record"
      on_vacancy           = "restore the occupant from this map"
    } if p.status == "deployed"
  }
}

output "seating" {
  description = "Occupied positions in the data halls"
  value       = local.human_pods
}
