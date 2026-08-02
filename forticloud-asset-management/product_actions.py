""" Copyright start
  Copyright (C) 2008 - 2023 Fortinet Inc.
  All rights reserved.
  FORTINET CONFIDENTIAL & FORTINET PROPRIETARY SOURCE CODE
  Copyright end """

from .make_rest_api_call import MakeRestApiCall


# Returns product list based on product SN search pattern or support package expiration date
def list_assets(config: dict, params: dict) -> dict:
    endpoint = "/products/list"  # edit endpoint
    method = "POST"  # GET/POST/PUT/DELETE
    serial_number = params.get("serial_number")
    expire_before = params.get("expire_before")
    product_model = params.get("product_model")
    # Deliberately NOT defaulted to "Registered": sending a status the caller did
    # not ask for silently drops every asset in any other state.
    status = params.get("status")

    # accountId is MANDATORY for Org-scope API users (optional for Local-scope);
    # without it the API rejects the call with errorCode 301. Resolved from the
    # connector config (account_id field) so it need not be re-entered per call.
    # The field is optional, so a Local-scope user leaves it blank and it arrives
    # as "" rather than None -- only validate once we know something was entered.
    account_id = config.get("account_id")
    if isinstance(account_id, str):
        account_id = account_id.strip()
    if account_id:
        try:
            account_id = int(account_id)
        except (TypeError, ValueError):
            raise ValueError("account_id must be a positive integer (e.g. 1245007)")

    data = {}
    # Per the FortiCare /products/list spec, at least one of serialNumber or
    # expireBefore must be present (errorCode 101 otherwise).
    if serial_number:
        data["serialNumber"] = serial_number
    if expire_before:
        data["expireBefore"] = expire_before
    if product_model:
        data["productModel"] = product_model
    if account_id:
        data["accountId"] = account_id
    if status:
        data["status"] = status

    forticare = MakeRestApiCall(config=config)
    response = forticare.make_request(endpoint=endpoint, method=method, headers=forticare.headers, json_data=data)
    return response



# Register multiple products and contracts in one request
def register_product(config: dict, params: dict) -> dict:
    endpoint = "/products/register"  # edit endpoint
    method = "POST"
    serial_number = params.get("serial_number")
    contract_number = params.get("contract_number", "").strip() or None
    description = params.get("description")
    asset_group_ids = params.get("asset_group_ids", []) or None
    replaced_serial_number = params.get("replaced_serial_number", "") or None
    additional_info = params.get("additional_info", "")
    cloud_key = params.get("cloud_key") or None
    is_government = params.get("is_government", False)

    data = {"registrationUnits": [
        {
            "serialNumber": serial_number,
            "contractNumber": contract_number,
            "description": description,
            "assetGroupIds": asset_group_ids,
            "replacedSerialNumber": replaced_serial_number,
            "additionalInfo": additional_info,
            "cloudKey": cloud_key,
            "isGovernment": is_government,
            # "location": {"ref": "#/locations/0"}
        }
    ]
    }

    forticare = MakeRestApiCall(config=config)
    response = forticare.make_request(endpoint=endpoint, method=method, headers=forticare.headers, json_data=data)
    return response


# Update description of a product
def update_description(config: dict, params: dict) -> dict:
    endpoint = "/products/description"  # edit endpoint
    method = "POST"  # GET/POST/PUT/DELETE
    serial_number = params.get("serial_number")
    description = params.get("description")
    data = {
        "serialNumber": serial_number,
        "description": description
    }

    forticare = MakeRestApiCall(config=config)
    response = forticare.make_request(endpoint=endpoint, method=method, headers=forticare.headers, json_data=data)
    return response


# Returns product detailed information, including active support coverage and associated licenses
def product_details(config: dict, params: dict) -> dict:
    endpoint = "/products/details"
    method = "POST"  # GET/POST/PUT/DELETE
    serial_number = params.get("serial_number")
    data = {
        "serialNumber": serial_number
    }

    forticare = MakeRestApiCall(config=config)
    response = forticare.make_request(endpoint=endpoint, method=method, headers=forticare.headers, json_data=data)
    return response


# Update description of a product
def update_location(config: dict, params: dict) -> dict:
    endpoint = "/products/location"  # edit endpoint
    method = "POST"  # GET/POST/PUT/DELETE
    serial_number = params.pop("serial_number")
    location_data = {k: v for k, v in params.items() if v}
    data = {
        "serialNumber": serial_number,
        "location": location_data
    }
    forticare = MakeRestApiCall(config=config)
    response = forticare.make_request(endpoint=endpoint, method=method, headers=forticare.headers, json_data=data)
    return response


# Decommission products using serial number
def decommission_product(config: dict, params: dict) -> dict:
    endpoint = "/products/decommission"  # edit endpoint
    method = "POST"  # GET/POST/PUT/DELETE
    serial_numbers = params.pop("serial_numbers")

    # convert serial numbers to a list if not already
    if type(serial_numbers) == str:
        serial_numbers = serial_numbers.split(",")
        serial_numbers = [serial_number.strip() for serial_number in serial_numbers]

    data = {
        "serialNumbers": serial_numbers,
    }
    forticare = MakeRestApiCall(config=config)
    response = forticare.make_request(endpoint=endpoint, method=method, headers=forticare.headers, json_data=data)
    return response
