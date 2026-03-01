import net
import ui
import uiToolTip
import player
import item
import exception
import chat
import constInfo
import uiScriptLocale

class ChangerWindow(ui.ScriptWindow):

	MAX_BONUSES = 5

	# Colori tooltip originali, in float (come uitooltip.py)
	HIGHLIGHT_MAX_COLOR = (228/255.0, 207/255.0, 177/255.0)	  # Oro tenue
	SPECIAL_POSITIVE_COLOR = (0.6911, 0.8754, 0.7068)			# Verde tenue
	SPECIAL_POSITIVE_COLOR2 = (0.8824, 0.9804, 0.8824)		   # Verde chiarissimo
	NORMAL_COLOR = (0.7607, 0.7607, 0.7607)					  # Grigio chiaro
	NEGATIVE_COLOR = (0.9, 0.4745, 0.4627)					   # Rosso tenue

	def __init__(self):
		ui.ScriptWindow.__init__(self)
		self.ChangerPosition = None
		self.ItemPosition = None
		self.ChangersCount = 0

		# Recupera la tabella massimali dal tooltip
		self.MAX_AFFECT_VALUE = getattr(uiToolTip.ItemToolTip, "MAX_AFFECT_VALUE", {})

	def __del__(self):
		ui.ScriptWindow.__del__(self)

	def LoadWindow(self):

		try:
			PythonScriptLoader = ui.PythonScriptLoader()
			PythonScriptLoader.LoadScriptFile(self, "UIScript/bonuschanger.py")
		except:
			exception.Abort("ChangerWindow.LoadDialog.LoadObject")

		try:
			self.TitleBar = self.GetChild("TitleBar")
			self.ItemsSlots = self.GetChild("ItemsSlots")
			self.Bonuses = [
				self.GetChild("BonusName1"),
				self.GetChild("BonusName2"),
				self.GetChild("BonusName3"),
				self.GetChild("BonusName4"),
				self.GetChild("BonusName5")
			]
			self.ChangeBonusButton = self.GetChild("ChangeButton")
		except:
			exception.Abort("ChangerWindow.LoadDialog.BindObject")

		self.ChangeBonusButton.SetEvent(ui.__mem_func__(self.ChangeBonus))
		self.TitleBar.SetCloseEvent(ui.__mem_func__(self.Close))
		self.ItemsSlots.SetOverInItemEvent(ui.__mem_func__(self.OverInItem))
		self.ItemsSlots.SetOverOutItemEvent(ui.__mem_func__(self.OverOutItem))
		self.ItemToolTip = uiToolTip.ItemToolTip()
		self.ItemToolTip.Hide()

	def OverInItem(self, slot):
		if self.ItemToolTip and self.ItemPosition is not None and self.ChangerPosition is not None:
			if slot == 0:
				self.ItemToolTip.SetInventoryItem(self.ItemPosition)
				self.ItemToolTip.Show()
			elif slot == 1:
				self.ItemToolTip.SetInventoryItem(self.ChangerPosition)
				self.ItemToolTip.Show()

	def OverOutItem(self):
		if self.ItemToolTip:
			self.ItemToolTip.Hide()

	def AddItems(self, itemPositon, changerPosition):
		if item.ITEM_TYPE_WEAPON == item.GetItemType() or item.ITEM_TYPE_ARMOR == item.GetItemType():
			attrSlot = [player.GetItemAttribute(itemPositon, i) for i in xrange(self.MAX_BONUSES)]
			# Verifica se almeno un bonus è valido
			has_bonus = any(attr[0] != 0 and attr[1] != 0 for attr in attrSlot)
			if not has_bonus:
				chat.AppendChat(chat.CHAT_TYPE_INFO, "L'oggetto selezionato non ha bonus!")
				return  # Non aprire la finestra

			for i in xrange(self.MAX_BONUSES):
				type = attrSlot[i][0]
				value = attrSlot[i][1]
				affectString = self.__GetBonusName(type, value)

				self.Bonuses[i].SetText("") #Clear old bonuses.
				if affectString:
					self.Bonuses[i].SetText(affectString)
					affectColor = self.__GetAttributeColor(i, value, type)
					self.Bonuses[i].SetFontColor(*affectColor)
				else:
					self.Bonuses[i].SetFontColor(*self.NORMAL_COLOR)
		else:
			return

		self.ItemsSlots.SetItemSlot(0, player.GetItemIndex(itemPositon), 0)
		self.ItemsSlots.SetItemSlot(1, player.GetItemIndex(changerPosition), player.GetItemCount(changerPosition))

		self.ItemPosition = itemPositon
		self.ChangerPosition = changerPosition

		self.ChangersCount = player.GetItemCount(self.ChangerPosition)
		self.Open()

	def __GetBonusName(self, affectType, affectValue):
		if affectType == 0 or affectValue == 0:
			return None
		try:
			return self.ItemToolTip.AFFECT_DICT[affectType](affectValue)
		except TypeError:
			pass
		except KeyError:
			pass

	# Logica colore identica al tooltip, con colori tenui originali
	def __GetAttributeColor(self, index, value, type=0):
		if type in self.MAX_AFFECT_VALUE and value == self.MAX_AFFECT_VALUE[type]:
			return self.HIGHLIGHT_MAX_COLOR
		if value > 0:
			if index >= 5:
				return self.SPECIAL_POSITIVE_COLOR2
			else:
				return self.SPECIAL_POSITIVE_COLOR
		elif value == 0:
			return self.NORMAL_COLOR
		else:
			return self.NEGATIVE_COLOR

	def FindAnotherChanger(self):
		if self.ChangerPosition is None:
			return None
		changer_vnum = player.GetItemIndex(self.ChangerPosition)
		inventory_size = player.INVENTORY_PAGE_SIZE * 4  # Modifica se hai inventari più grandi!
		for i in xrange(inventory_size):
			if i == self.ChangerPosition:
				continue
			if player.GetItemIndex(i) == changer_vnum and player.GetItemCount(i) > 0:
				return i
		return None

	def ChangeBonus(self):
		# Check if no changer or changer finished, try to find a new one in inventory
		if self.ChangerPosition is None or player.GetItemCount(self.ChangerPosition) == 0:
			nextChanger = self.FindAnotherChanger()
			if nextChanger is not None:
				self.ChangerPosition = nextChanger
				self.ChangersCount = player.GetItemCount(self.ChangerPosition)
				self.ItemsSlots.SetItemSlot(1, player.GetItemIndex(self.ChangerPosition), self.ChangersCount)
			else:
				chat.AppendChat(chat.CHAT_TYPE_INFO, uiScriptLocale.BONUS_CHANGER_ERROR)
				self.ItemsSlots.SetItemSlot(1, 0, 0)
				return

		if self.ItemPosition is None:
			return

		if self.ChangersCount > 0:
			self.ChangersCount -= 1
			net.SendItemUseToItemPacket(self.ChangerPosition, self.ItemPosition)

			if player.GetItemIndex(self.ChangerPosition) != 0 and self.ChangersCount > 0:
				self.ItemsSlots.SetItemSlot(1, player.GetItemIndex(self.ChangerPosition), self.ChangersCount)
			else:
				nextChanger = self.FindAnotherChanger()
				if nextChanger is not None:
					self.ChangerPosition = nextChanger
					self.ChangersCount = player.GetItemCount(self.ChangerPosition)
					self.ItemsSlots.SetItemSlot(1, player.GetItemIndex(self.ChangerPosition), self.ChangersCount)
				else:
					self.ItemsSlots.SetItemSlot(1, 0, 0)
					chat.AppendChat(chat.CHAT_TYPE_INFO, uiScriptLocale.BONUS_CHANGER_ERROR)
		else:
			nextChanger = self.FindAnotherChanger()
			if nextChanger is not None:
				self.ChangerPosition = nextChanger
				self.ChangersCount = player.GetItemCount(self.ChangerPosition)
				self.ItemsSlots.SetItemSlot(1, player.GetItemIndex(self.ChangerPosition), self.ChangersCount)
				self.ChangeBonus()  # Try again now that we have another changer
			else:
				chat.AppendChat(chat.CHAT_TYPE_INFO, uiScriptLocale.BONUS_CHANGER_ERROR)

	def OnUpdate(self):
		if constInfo.IS_BONUS_CHANGER:
			attrSlot = [player.GetItemAttribute(self.ItemPosition, i) for i in xrange(self.MAX_BONUSES)]
			for i in xrange(self.MAX_BONUSES):
				type = attrSlot[i][0]
				value = attrSlot[i][1]
				affectString = self.__GetBonusName(type, value)

				self.Bonuses[i].SetText("") #Clear old bonuses.
				if affectString:
					self.Bonuses[i].SetText(affectString)
					affectColor = self.__GetAttributeColor(i, value, type)
					self.Bonuses[i].SetFontColor(*affectColor)
				else:
					self.Bonuses[i].SetFontColor(*self.NORMAL_COLOR)
		else:
			return

	def Destroy(self):
		self.Close()

	def OnPressEscapeKey(self):
		self.Close()
		return True

	def Close(self):
		if self.IsShow():
			self.ChangerPosition = None
			self.ItemPosition = None
			constInfo.IS_BONUS_CHANGER = False
			self.Hide()

	def Open(self):
		constInfo.IS_BONUS_CHANGER = True
		self.Show()