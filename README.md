# FortiSOAR FortiCloud Asset Management connector

Asset Management is an easy-to-use portal to register, organize and view all Fortinet products and services in FortiCloud. New products, licenses, or contracts can be registered and managed with the Asset Management portal. Registered products are displayed in the Product List as well as a customizable folder structure called My Assets.

- Name `forticloud-asset-management`, version 1.0.0
- Publisher: Fortinet CSE
- Category: Asset Management
- `cs_approved`: true

## Configuration

| Field | Title | Type | Required |
|---|---|---|---|
| `server_url` | Server URL | text | yes |
| `api_id` | API ID | text | yes |
| `password` | Password | password | yes |
| `client_id` | Client ID | text | yes |
| `account_id` | Account ID | text | no |
| `verify_ssl` | Verify SSL | checkbox | yes |

## Operations (10)

| Operation | Title | What it does |
|---|---|---|
| `list_assets` | List Assets | Retrieves the list of products from FortiCloud Asset Management based on product serial number or support package expiration date. |
| `register_product` | Register Product | Register products/contracts in one request to FortiCloud Asset Management based on the serial number, Contract Number, and other input parameters you have specified. |
| `update_description` | Update Description | Updates a description of a product in FortiCloud Asset Management based on the serial number and description you have specified. |
| `product_details` | Get Product Details | Retrieves the detailed product information, including active support coverage and associated licenses, from FortiCloud Asset Management based on the serial number you have specified. |
| `update_location` | Update Location | Updates a location of a product in FortiCloud Asset Management based on the serial number, address, city, and other input parameters you have specified. |
| `decommission_product` | Decommission Product | Decommission one or more products in FortiCloud Asset Management based on comma-separated serial numbers you have specified. |
| `register_license` | Register License | Register a license in FortiCloud Asset Management based on the serial number, license registration code, and other input parameters you have specified. |
| `download_license` | Download License | Downloads a license key file from FortiCloud Asset Management based on the serial number you have specified. |
| `generic_api_call` | Generic API Call | Allows querying a generic API endpoint in FortiCloud Asset Management based on the endpoint and the HTTP method for the API call that you have specified. |
| `register_service` | Register Service | Register a subscription contract (e.g. VM-S) to generate serial number in FortiCloud Asset Management based on the contract number and other input parameters you have specified. |

## Installation

Package the `forticloud-asset-management` directory as a `.tgz` whose single top-level
directory is named `forticloud-asset-management` (matching `info.json`), and import it through
**Content Hub > Manage > Import**.

## More in this repo

- [`docs/cyops-connector-forticloud-asset-management-v1.0.0.md`](docs/cyops-connector-forticloud-asset-management-v1.0.0.md)
- `forticloud-asset-management/playbooks/`: sample playbooks shipped with the connector
