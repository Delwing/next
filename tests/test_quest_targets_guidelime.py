import unittest

import test_quest_targets as addon


class GuidelimeTests(unittest.TestCase):
    setUp = addon.QuestTargetsTests.setUp

    def test_master_follows_published_guidelime_targets(self):
        self.lua.execute(r'''
            local interface, loaded = 16001, false
            GetBuildInfo=function() return '', '', '', interface end
            C_AddOns={IsAddOnLoaded=function(name) return name=='Guidelime' and loaded end}
            GuidelimeDataChar={currentGuide='Test guide',showTargetButtons='LEFT'}
            local giver=CreateFrame("Button","GuidelimeTargetButton1",UIParent)
            giver.npc, giver.npcId = 'Quest Giver', 123
            giver:SetAttribute('macrotext', '/cast Unrelated Spell')
            local mob=CreateFrame("Button","GuidelimeTargetButton2",UIParent)
            mob.npc, mob.npcId = 'Waldwolf', 124
            boot()
            local app, master=NS.app, NS.UI.master
            assert(not master.entry.names['Quest Giver'])
            loaded=true
            event('ADDON_LOADED','Guidelime'); flush()
            assert(master.entry.names['Quest Giver'] and master.entry.finisherNames['Quest Giver'])
            assert(master.entry.names.Waldwolf and not master.entry.finisherNames.Waldwolf)
            assert(not NS.RestedXP.button)
            NS.UI.Settings(app)
            assert(NS.UI.settings.guidelimeToggle.enabled and NS.UI.settings.guidelimeToggle:GetChecked())
            local function click()
                master.scripts.PreClick(master,'LeftButton',false)
                assert(not (master:GetAttribute('macrotext1') or ''):find('Unrelated Spell',1,true))
            end
            giver.npc, giver.npcId = 'Quest Receiver', 456
            mob.npc, mob.npcId = 'Named Mob', 457
            click()
            assert(master.entry.names['Quest Receiver'] and master.entry.names['Named Mob'])
            assert(not master.entry.names['Quest Giver'])
            app.db.masterAllModules=false
            click()
            assert(not master.entry.names['Named Mob'] and master.entry.names.Waldwolf)
            app.db.masterAllModules=true
            app.db.guidelimeIntegration=false
            click()
            assert(not master.entry.names['Quest Receiver'])
            app.db.guidelimeIntegration=nil
            giver:Hide(); mob:Hide()
            click()
            assert(master.entry.names.Waldwolf and not master.entry.names['Named Mob'])
            giver:Show()
            giver.npc='Bad;name'
            click()
            assert(not master.entry.names['Bad;name'])
            giver.npc='Next Guide NPC'
            GuidelimeDataChar.currentGuide=nil
            click()
            assert(not master.entry.names['Next Guide NPC'])
            GuidelimeDataChar.currentGuide='Next guide'
            GuidelimeDataChar.showTargetButtons=false
            click()
            assert(not master.entry.names['Next Guide NPC'])
            GuidelimeDataChar.showTargetButtons='LEFT'
            interface=120105
            click()
            assert(not master.entry.names['Next Guide NPC'])
        ''')
