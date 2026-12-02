# Assignment1
# Smart Delivery Management System

class DeliveryAddress:
    def __init__(self, city, street, buildingnumber):
        self.city = city
        self.street = street
        self.BuildingNumber = buildingnumber

    def GetFullAddess(self):
        return f"{self.BuildingNumber},{self.street},{self.city}"


addr1 = DeliveryAddress("Cairo", "El Galaa St", 23)
addr2 = addr1
addr2.city = "Mansoura"

print(addr1.GetFullAddess())
print(addr2.GetFullAddess())


class Shipment:
    def __init__(self, trackingcode, description, weight, deliveryfee, destination):
        self._trackingcode = trackingcode
        self._description = description
        self._weight = weight
        self._deliveryfee = deliveryfee
        self.destination = destination

    @property
    def TrackingCode(self):
        return self._trackingcode

    @property
    def Description(self):
        return self._description

    @Description.setter
    def Description(self, value):
        if value and len(value.strip()) > 0:
            self._description = value.strip()
        else:
            raise ValueError('Description cannot be empty')
    @property
    def Weight(self):
        return self._weight

    @Weight.setter
    def Weight(self, value):
        if value > 0:
            self._weight = value
        else:
            raise ValueError('Weights cannot be negative nor equal zero')

    @property
    def DeliveryFee(self):     # can see the balance
        return self._deliveryfee


    def DeliveryFee(self, value):  # no setter
        if value >= 0:
            self._deliveryfee = value

    @property
    def Destination(self):
        return self.destination

    @Destination.setter
    def Destination(self, value):
        if isinstance(value, DeliveryAddress):
            self.destination = value
        else:
            raise ValueError('Must be an DeliveryAddress ')

    @property
    def EstimatedCost(self):
        return self._deliveryfee + (self._weight * 5)
    def UpdateDeliveryFee(self,newFee):
        if newFee > 0:
            self._deliveryfee = newFee
    def  PrintShipment(self):
        print(f'TrackingCode:{self._trackingcode}')
        print(f'Description:{self._description}')
        print(f'Weight:{self._weight}KG')
        print(f'DeliveryFee:{self._deliveryfee}EGP')
        print(f'Destination:{self.destination}')
        print(f'EstimatedCost:{self.EstimatedCost}EGP')


class DeliveryCenter:
  def __init__(self):
    self._Shipment=[]
  def __getitem__(self,index):
    if 0<= index <len(self._Shipment):
      return self._Shipment[index]
    return None
  def __setitem__(self,index,value):
    if 0<= index<len(self._Shipment):
        self._Shipment[index] = value
  def AddShipment(self,shipment):
        self._Shipment.append(shipment)
        return True


def main():
   center = DeliveryCenter()
   for i in range(3):
      print(f'Enter Shipment {i+1} Data')
      trackingcode=input('Tracking code:')
      description=input('Description:')
      weight=float(input('Weight:'))
      deliveryfee=float(input('Delivery Fee:'))
      city=input('City:')
      street=input('Street:')
      buildingnumber=int(input('Building Number:'))
      address=DeliveryAddress(city,street,buildingnumber)
      shipment=Shipment(trackingcode,description,weight,deliveryfee,address)
      if center.AddShipment(shipment):
        print('Shipment added successfully.')
   print('---All Shipments')
   for i in range(3):
      print(f'Ship{i+1}:')
      center[i].PrintShipment()
      print()

   trackingcode=input('Enter a tracking code to search:')
   found=False
   for i in range(3):
       if center[i] and center[i].TrackingCode == trackingcode:
          print(f'Shipment found: {trackingcode}-{center[i].Description}')
          found=True
          break
       else:
        print("Shipment not found.")
print("--- DeliveryAddress Copy Behavior ---")
addr1=DeliveryAddress('Cairo','Hegaz',81)
print('Before:')
print('addr1:',addr1.GetFullAddess())
addr1=addr2
print('addr2:',addr2.GetFullAddess())
addr2.city='Menoufia'
print('After:')
print(f'addr1:{addr1.GetFullAddess()}')
print(f'addr2:{addr2.GetFullAddess()}')
if __name__ == "__main__":
    main()





















